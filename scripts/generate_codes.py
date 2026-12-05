#!/usr/bin/env python3
"""Generate one-time Stampbook stamp codes for a program.

Usage:
    python3 scripts/generate_codes.py <programID> <count>
    python3 scripts/generate_codes.py --self-test

Prints one customer secret per line, then the hashesCSV to paste into the
realm's RegisterCodes(programID, hashesCSV, codeDays) call.

Hash formula (must match stampbook.gno HashSecret exactly):
    sha256("stampbook:<programID>:<secret>") as lowercase hex

Keep the secrets private until each is handed to a customer: anyone who
knows a secret can claim that stamp. Only the hashes go on-chain.
"""

import hashlib
import secrets
import sys

# Verified against stampbook_test.gno TestHashSecretVector.
VECTOR_PROGRAM_ID = 1
VECTOR_SECRET = "demo-secret-1"
VECTOR_HASH = "0211cf22941bcad2ca42bb75da16bdafbcb3c7b638488674d6f28bcddb992ddf"


def hash_secret(program_id: int, secret: str) -> str:
    return hashlib.sha256(f"stampbook:{program_id}:{secret}".encode()).hexdigest()


def main() -> int:
    if len(sys.argv) == 2 and sys.argv[1] == "--self-test":
        got = hash_secret(VECTOR_PROGRAM_ID, VECTOR_SECRET)
        assert got == VECTOR_HASH, f"hash mismatch: {got} != {VECTOR_HASH}"
        print("self-test ok:", got)
        return 0
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    program_id = int(sys.argv[1])
    count = int(sys.argv[2])
    if program_id < 1 or not (1 <= count <= 50):
        print("programID must be >= 1 and count in 1..50 (realm batch cap)")
        return 2
    codes = [secrets.token_urlsafe(18) for _ in range(count)]
    print("# Customer secrets (keep private, hand out one per stamp):")
    for code in codes:
        print(code)
    print("# hashesCSV for RegisterCodes:")
    print(",".join(hash_secret(program_id, code) for code in codes))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
