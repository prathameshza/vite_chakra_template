import os
import subprocess
import sys

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

def run(cmd, cwd=PROJECT_DIR):
    print(f"\n>>> Running: {cmd}\n")
    result = subprocess.run(cmd, cwd=cwd, shell=True)
    if result.returncode != 0:
        print(f"❌ Command failed: {cmd}")
        sys.exit(result.returncode)

def main():
    print("🚀 Starting Android build pipeline...")

    # Step 1: Build Vite
    run("npm run build")

    # Step 2: Copy web assets to Capacitor
    run("npx cap copy")

    # Step 3: Sync Android platform
    run("npx cap sync android")

    # Step 4: Build or open Android Studio
    if len(sys.argv) > 1 and sys.argv[1] == "--build":
        print("📦 Running Android Gradle build...")
        run("./android/gradlew assembleDebug", cwd=os.path.join(PROJECT_DIR, "android"))
        print("✔ APK built successfully!")
    else:
        print("📂 Opening Android Studio...")
        run("npx cap open android")

    print("\n🎉 Done!")

if __name__ == "__main__":
    main()
