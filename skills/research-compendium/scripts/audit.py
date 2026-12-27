import argparse
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path, PurePosixPath, PureWindowsPath
import re
import sys


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def reject_constant(value):
    raise ValueError("non-finite JSON number")


def parse(data):
    return json.loads(data, object_pairs_hook=unique_fields, parse_float=Decimal,
                      parse_constant=reject_constant)


def require_text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("expected nonempty text")
    return value


def fields(value, required):
    if not isinstance(value, dict) or set(value) != set(required):
        raise ValueError(f"expected fields {sorted(required)}")


def portable_path(name):
    path = PurePosixPath(require_text(name))
    if (path.as_posix() != name or not path.parts or path.is_absolute()
            or PureWindowsPath(name).drive or "\\" in name or ":" in name
            or any(part.startswith(".") for part in path.parts)):
        raise ValueError("restricted reproduction: require a portable package-relative path")
    return path


def digest(path):
    result = sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(block)
    return result.hexdigest()


def thresholds(check):
    fields(check, {"expected", "atol", "rtol"})
    expected, atol, rtol = [Fraction(require_text(check[key])) for key in ("expected", "atol", "rtol")]
    if atol < 0 or rtol < 0:
        raise ValueError("tolerances must be nonnegative")
    return expected, atol + rtol * abs(expected)


def inventory(root):
    if root.is_symlink():
        raise ValueError("symbolic package root")
    for item in root.iterdir():
        if item.is_symlink():
            raise ValueError("symbolic link in package")
        if item.is_dir():
            yield from inventory(item)
        elif item.is_file():
            yield item
        else:
            raise ValueError("special file in package")


def audit(manifest, root, result=None):
    fields(manifest, {"schema", "revision", "environment", "command", "files", "claims", "restricted", "limits"})
    if type(manifest["schema"]) is not int or manifest["schema"] != 1:
        raise ValueError("unsupported manifest schema")
    for key in ("revision", "environment", "limits"):
        require_text(manifest[key])
    command = manifest["command"]
    if not isinstance(command, list) or not command:
        raise ValueError("record the command as a nonempty argument list")
    for token in command:
        arg = require_text(token).split("=", 1)[-1]
        if PureWindowsPath(arg).anchor or ".." in PureWindowsPath(arg).parts or arg.startswith("~"):
            raise ValueError("restricted reproduction: command uses an external location")
    restrictions = manifest["restricted"]
    if not isinstance(restrictions, list):
        raise TypeError("restricted must list withheld inputs with reasons")
    for reason in restrictions:
        require_text(reason)
    files = manifest["files"]
    if not isinstance(files, dict) or not files or "manifest.json" in files:
        raise ValueError("list the supplied files separately from manifest.json")
    # 先检查完整目录，避免把未声明的文件或链接混入复现包。
    present = {path.relative_to(root).as_posix() for path in inventory(root)}
    present.discard("manifest.json")
    if present - set(files):
        raise ValueError("undeclared files in package")
    missing = set(files) - present
    for name, entry in files.items():
        path = root / portable_path(name)
        fields(entry, {"role", "source", "sha256"})
        require_text(entry["source"])
        if entry["role"] not in {"code", "input", "environment", "notice", "evidence"}:
            raise ValueError("unknown file role")
        if not re.fullmatch("[0-9a-f]{64}", require_text(entry["sha256"])):
            raise ValueError("invalid SHA-256")
        if name in present and digest(path) != entry["sha256"]:
            raise ValueError(f"file hash changed: {name}")
    claims = manifest["claims"]
    if not isinstance(claims, list) or not claims:
        raise ValueError("provide at least one claim")
    ids, metrics = set(), set()
    for claim in claims:
        fields(claim, {"id", "statement", "evidence", "checks"})
        identifier = require_text(claim["id"])
        require_text(claim["statement"])
        if identifier in ids:
            raise ValueError("duplicate claim ID")
        ids.add(identifier)
        sources = claim["evidence"]
        if not isinstance(sources, list) or not sources or set(sources) - set(files):
            raise ValueError("claim evidence must refer to declared files")
        checks = claim["checks"]
        if not isinstance(checks, dict) or not checks:
            raise ValueError("provide a numeric check per claim")
        for key, check in checks.items():
            metrics.add(require_text(key))
            thresholds(check)
    if missing or restrictions:
        return {"status": "restricted", "missing_files": len(missing), "restrictions": len(restrictions)}
    for claim in claims:
        roles = {files[name]["role"] for name in claim["evidence"]}
        if not {"input", "code"} <= roles:
            raise ValueError("numeric claims must link to their input and code")
    report = {"status": "files_checked", "revision": manifest["revision"], "claims": sorted(ids)}
    if result is None:
        return report
    fields(result, metrics)
    # 数值用十进制原文转成有理数，避免大整数或容差边界的舍入。
    for claim in claims:
        for key, check in claim["checks"].items():
            if type(result[key]) not in (int, Decimal):
                raise TypeError("expected a finite JSON number")
            expected, tolerance = thresholds(check)
            if abs(Fraction(result[key]) - expected) > tolerance:
                raise ValueError(f"outside tolerance for {claim['id']}: {key}")
    report["status"] = "supplied_results_match"
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Audit a numeric compendium without running its commands.")
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--result", help="JSON path outside the package, or - for stdin")
    args = parser.parse_args()
    if args.manifest.name != "manifest.json" or args.manifest.is_symlink():
        parser.error("supply a regular manifest.json")
    spec = parse(args.manifest.read_text(encoding="utf-8"))
    output = None
    if args.result is not None:
        output = parse(sys.stdin.read() if args.result == "-" else Path(args.result).read_text(encoding="utf-8"))
        if not isinstance(output, dict):
            parser.error("result must be a JSON object")
    response = audit(spec, args.manifest.parent, output)
    print(json.dumps(response, indent=2))
    if response["status"] == "restricted":
        raise SystemExit(2)
