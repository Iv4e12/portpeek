import shutil
import subprocess

def inspect ():
  print("\n === STORAGE INSPECTOR ===\n")

  try:
    result = subprocess.run(
      [
        "lsblk",
        "-o",
	"NAME,SIZE,FSTYPE,TYPE,MOUNTPOINTS",
	"-e",
	"7"
      ],
      capture_output=True,
      text=True,
      check=True
    )
    
    print(" DISKS AND PARTITIONS\n")
    
    if result.stdout.strip():
       for line in result.stdout.splitlines():
         print(f" {line}")
    else:
      print(" No storage devices found.")

  except FileNotFoundError:
    print(" Error: lsblk is not installed")

  except subprocess.CalledProcessError:
    print(" Error: Could not retrieve storage devices.")

  print("\n FILESYSTEM USAGE\n")

  try:
    result = subprocess.run(
      ["df", "-h", "-T", "-x", "tmpfs" "-x", "devtmpfs"],
      capture_output=True,
      text=True,
      check=True
    )

    print(result.stdout)

  except subprocess.CalledProcessError:
    print(" Error: Could not retrieve filesystem usage.")

  input("\n Press enter to return...")
