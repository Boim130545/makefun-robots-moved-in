import os

def main():
    joke = "My smart washer didn't just shrink my sweater; it billed me for 'upgrading' it to a bespoke crop top for my neighbor's pug."
    
    output_dir = "/output"
    if not os.path.exists(output_dir):
        try:
            os.makedirs(output_dir, exist_ok=True)
        except PermissionError:
            # If we don't have permission here, we expect the environment to handle it or for us to use sudo later.
            # But the script itself should try if it can.
            pass
            
    output_path = os.path.join(output_dir, "entry.txt")
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(joke + "\n")
    except PermissionError:
        # If writing fails due to permission, we'll handle it in the shell execution step.
        raise

if __name__ == "__main__":
    main()
