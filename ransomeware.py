import argparse
import os

def get_args():
    parser = argparse.ArgumentParser()

    parser.add_argument("--file_path")
    parser.add_argument("--alg", default="ceaser encrypt")
    parser.add_argument("--key", type=int, default=3)
    parser.add_argument("--r", action='store_true')

    return parser.parse_args()

args = get_args()

def encrypt_string(content, key):
    listed_content = list(content)
    encrypted_list = []
    for i in listed_content:
        encrypted_list.append(chr(ord(i) - key))
    return "".join(encrypted_list)


def encrypt_file(full_path, key):
    with open(full_path, "r") as file:
        content = file.read()

    encrypted_string = encrypt_string(content, key)

    os.remove(full_path)

    new_name = full_path + ".enc"
    with open(new_name, "w") as file:
        file.write(encrypted_string)


def encrypt_directory(path, recursive, key):
    if not recursive:
        for item in os.listdir(path):
            full_path = os.path.join(path, item)
            if os.path.isfile(full_path):
                encrypt_file(full_path, key)
    else:
        for root, dirs, files in os.walk(path):
            for name in files:
                full_path = os.path.join(root, name)
                encrypt_file(full_path, key)


def ceaser_encrypt(file_path, alg, r, key):

    if os.path.isfile(file_path):
        encrypt_file(file_path, key)

    elif os.path.isdir(file_path):
        encrypt_directory(file_path, r, key)

    else:
        print(f"{file_path} does not exist or wrong file type")


if args.alg == "ceaser encrypt":
    ceaser_encrypt(args.file_path, args.alg, args.r, args.key)
else:
    print(f"{args.alg} is not valid encryption")
