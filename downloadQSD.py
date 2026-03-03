import requests
import sys
import os

def download_file(url, target_name=None):
    if not target_name:
        # Extracts "Q-SYS Designer Installer 10.1.1-2602.001.exe" from the URL
        target_name = url.split('/')[-1].replace('%20', ' ')

    print(f"Downloading: {target_name}")
    print(f"From: {url}")

    try:
        with requests.get(url, stream=True) as r:
            r.raise_for_status()
            total_size = int(r.headers.get('content-length', 0))
            downloaded = 0
            
            with open(target_name, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)
                        # Print progress percentage
                        if total_size > 0:
                            done = int(50 * downloaded / total_size)
                            sys.stdout.write(f"\r[{'=' * done}{' ' * (50-done)}] {downloaded/(1024*1024):.2f}MB / {total_size/(1024*1024):.2f}MB")
                            sys.stdout.flush()
            
            print(f"\nDownload Complete: {os.path.abspath(target_name)}")
    except Exception as e:
        print(f"\nError occurred: {e}")
        sys.exit(1)

if __name__ == "__main__":
    # URL provided by the user
    target_url = "https://nxs-prod01.qsc.com/repository/qsys-all/10.1.1/2602.001-4e08545a18137f852049b9373143f8502da0a740/Q-SYS%20Designer%20Installer%2010.1.1-2602.001.exe"
    
    # Allow URL override via command line if needed
    if len(sys.argv) > 1:
        target_url = sys.argv[1]
        
    download_file(target_url)