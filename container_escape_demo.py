# Python script demonstrating Linux namespace isolation concepts used in containers
import os
import sys
import subprocess

def demonstrate_namespaces():
    print("--- Linux Namespace Isolation Demo ---")
    print(f"Current Process PID (Host view): {os.getpid()}")
    
    # Check if we can see host mounts or process table
    print("Listing /proc/1/ns (Namespaces of init/host):")
    try:
        ns_files = os.listdir('/proc/1/ns')
        print(ns_files)
    except Exception as e:
        print(f"Could not access host namespaces: {e}")

    # Explanation of Container Escape concept based on the article:
    print("\n[Security Concept]")
    print("Containers share the host kernel. If a container shares the host's PID namespace")
    print("or IPC namespace, or runs with privileged capabilities (--privileged), an attacker")
    print("can break out of the isolation boundary (Container Escape) and inspect the host.")

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'child':
        # Inside the 'container' (isolated namespace simulation)
        os.unshare(subprocess.CLONE_NEWPID | subprocess.CLONE_NEWNS)
        print("[Child] Spawned in new namespace. PID inside:", os.getpid())
        sys.exit(0)
        
    demonstrate_namespaces()
