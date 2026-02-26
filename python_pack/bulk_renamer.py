import os
import argparse

def rename_files(directory, prefix):
    for count, filename in enumerate(os.listdir(directory)):
        extension = os.path.splitext(filename)[1]
        new_name = f"{prefix}_{str(count).zfill(3)}{extension}"
        source = os.path.join(directory, filename)
        destination = os.path.join(directory, new_name)
        os.rename(source, destination)
    print(f"Successfully renamed files in {directory} with prefix '{prefix}'.")

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Bulk rename files in a directory.')
    parser.add_argument('dir', type=str, help='Target directory')
    parser.add_argument('prefix', type=str, help='New prefix for files')
    args = parser.parse_args()
    rename_files(args.dir, args.prefix)
