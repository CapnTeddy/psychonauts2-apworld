import subprocess
import sys
import os

def run_scripts():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    # execution order
    scripts = [
        "generate_ap_data.py",
        "generate_lua_map.py",
        "gen req.py",
        "sanity_check.py"
    ]

    for script in scripts:
        script_path = os.path.join(base_dir, script)
        if not os.path.exists(script_path):
            print(f"Could not find '{script}' in the current directory.")
            sys.exit(1)

        print(f"Running {script}")
        try:
            result = subprocess.run(
                [sys.executable, script_path],
                check=True,
                text=True
            )
            print(f"Finished {script}\n")
            
        except subprocess.CalledProcessError as e:
            print(f"\nFailed while executing '{script}'.")
            print(f"Exit code: {e.returncode}")
            sys.exit(1)

    print("=== All scripts executed successfully! ===")

if __name__ == "__main__":
    run_scripts()