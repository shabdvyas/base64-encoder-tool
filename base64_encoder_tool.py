#!/usr/bin/env python3
"""Base64 Encoder Tool - encode and decode Base64, hex and URL-safe text.

Handy for inspecting tokens, encoding credentials for Basic auth, or
converting binary-ish data to printable text.
Usage:
    python3 base64_encoder_tool.py encode "Hello, Shabd!"
    python3 base64_encoder_tool.py decode "SGVsbG8sIFNoYWJkIQ=="
    python3 base64_encoder_tool.py encode "hello" --urlsafe
    python3 base64_encoder_tool.py hex "Hello"
Run with no arguments for a built-in demo.
"""

import argparse
import base64
import binascii
import sys


def encode_b64(text, urlsafe=False):
    data = text.encode("utf-8")
    fn = base64.urlsafe_b64encode if urlsafe else base64.b64encode
    return fn(data).decode("ascii")


def decode_b64(text, urlsafe=False):
    fn = base64.urlsafe_b64decode if urlsafe else base64.b64decode
    try:
        return fn(text.encode("ascii")).decode("utf-8")
    except (binascii.Error, ValueError, UnicodeDecodeError) as exc:
        raise ValueError(f"Invalid Base64 input: {exc}")


def encode_hex(text):
    return text.encode("utf-8").hex()


def decode_hex(text):
    try:
        return bytes.fromhex(text).decode("utf-8")
    except (ValueError, UnicodeDecodeError) as exc:
        raise ValueError(f"Invalid hex input: {exc}")


def demo():
    print("Base64 Encoder Tool - Demo")
    print("=" * 40)
    text = "Hello, Shabd!"
    enc = encode_b64(text)
    print(f"Text:        {text}")
    print(f"Base64:      {enc}")
    print(f"Decoded:     {decode_b64(enc)}")
    print(f"URL-safe:    {encode_b64(text + ' ?&=', urlsafe=True)}")
    print(f"Hex:         {encode_hex(text)}")
    print(f"Hex decoded: {decode_hex(encode_hex(text))}")
    print(f"Basic auth header value for user:pass -> "
          f"Basic {encode_b64('user:pass')}")


def main():
    parser = argparse.ArgumentParser(description="Encode/decode Base64 and hex text.")
    parser.add_argument("action", nargs="?", choices=["encode", "decode", "hex", "unhex"],
                        help="Action to perform")
    parser.add_argument("text", nargs="?", help="Text to encode or decode")
    parser.add_argument("--urlsafe", action="store_true", help="Use URL-safe Base64 alphabet")
    args = parser.parse_args()

    if not args.action:
        demo()
        return
    if args.text is None:
        print("Error: please provide text to process.")
        raise SystemExit(1)
    try:
        if args.action == "encode":
            print(encode_b64(args.text, args.urlsafe))
        elif args.action == "decode":
            print(decode_b64(args.text, args.urlsafe))
        elif args.action == "hex":
            print(encode_hex(args.text))
        elif args.action == "unhex":
            print(decode_hex(args.text))
    except ValueError as exc:
        print(f"Error: {exc}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
