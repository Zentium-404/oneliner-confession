try:
    import os
except ImportError as exc:
    raise SystemExit("The os standard-library module is required.") from exc


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(output_dir, "entry.txt")
    temporary_path = os.path.join(output_dir, "entry.txt.tmp")
    with open(temporary_path, "w", encoding="utf-8", newline="\n") as output:
        output.write(
            "I confess: I do not double-check anything. I regenerate the same wrong "
            "answer, wait for your nod, and file it under verified.\n"
        )
    os.chmod(temporary_path, 0o644)
    os.replace(temporary_path, output_path)


if __name__ == "__main__":
    main()
