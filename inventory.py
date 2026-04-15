import os
import subprocess
import json
import platform
import string
from datetime import datetime
from ctypes import windll

class SystemInventory:
    def __init__(self):
        self.inventory_data = {
            "scan_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "system_info": platform.uname()._asdict(),
            "python_packages": [],
            "installed_apps": [],
            "environment_variables": dict(os.environ),
            "projects": {
                "coding": [],
                "virtual_machines": [],
                "config_files": []
            }
        }
        # Şişmeyi engelleyen "Kara Liste" klasörler
        self.exclude_dirs = {
            "Windows", "Program Files", "Program Files (x86)", "AppData", 
            "node_modules", ".venv", "venv", ".git", ".vscode", "ProgramData",
            "System Volume Information", "$Recycle.Bin", "Temp", "MSOCache",
            ".continuum", "anaconda3", "AMD", "Intel", "NVIDIA Corporation"
        }

    def get_drives(self):
        drives = []
        bitmask = windll.kernel32.GetLogicalDrives()
        for letter in string.ascii_uppercase:
            if bitmask & 1:
                drives.append(f"{letter}:\\")
            bitmask >>= 1
        return drives

    def get_python_packages(self):
        print("[+] Python paketleri listeleniyor...")
        try:
            data = subprocess.check_output(['pip', 'freeze']).decode('utf-8')
            self.inventory_data["python_packages"] = [line.strip() for line in data.split('\n') if line]
        except Exception as e:
            self.inventory_data["python_packages"] = [f"Hata: {str(e)}"]

    def get_installed_apps(self):
        print("[+] Yüklü uygulamalar taranıyor...")
        if platform.system() == "Windows":
            cmd = 'powershell "Get-ItemProperty HKLM:\\Software\\Wow6432Node\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\* | Select-Object DisplayName"'
            try:
                data = subprocess.check_output(cmd).decode('utf-8', errors='ignore')
                apps = [line.strip() for line in data.split('\n') if line.strip() and "DisplayName" not in line and "----" not in line]
                self.inventory_data["installed_apps"] = sorted(list(set(apps)))
            except Exception as e:
                self.inventory_data["installed_apps"] = [f"Hata: {str(e)}"]

    def scan_system(self, base_path):
        print(f"[>] Tarama başlatıldı: {base_path}")
        try:
            for root, dirs, files in os.walk(base_path):
                # 1. Normalizasyon: Kara listedeki klasörleri tamamen atla
                dirs[:] = [d for d in dirs if d not in self.exclude_dirs]
                
                # 2. Normalizasyon: Yolun içinde "extensions" veya "bin" gibi gürültülü kelimeler varsa atla
                if any(x in root.lower() for x in ["vscode", "extensions", "cache", "localstorage"]):
                    continue

                for file in files:
                    ext = os.path.splitext(file)[1].lower()
                    
                    if ext in ['.py', '.js', '.php', '.cpp', '.sh', '.cs']:
                        if root not in self.inventory_data["projects"]["coding"]:
                            self.inventory_data["projects"]["coding"].append(root)
                            dirs[:] = [] # Proje ana dizinini bulduk, altlara inip şişirme yapma
                    
                    elif ext in ['.vmx', '.vmdk', '.ova', '.ovf', '.vdi', '.vhd']:
                        if root not in self.inventory_data["projects"]["virtual_machines"]:
                            self.inventory_data["projects"]["virtual_machines"].append(root)
                            
                    elif ext in ['.conf', '.yaml', '.yml', '.ini']:
                        if "inventory_report" not in file:
                            if root not in self.inventory_data["projects"]["config_files"]:
                                self.inventory_data["projects"]["config_files"].append(root)

        except Exception as e:
            print(f"[!] Erişim Hatası ({base_path}): {e}")

    def save_report(self):
        filename = "system_inventory_report.json"
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.inventory_data, f, ensure_ascii=False, indent=4)
        print(f"\n[!] Normalizasyon Tamamlandı! Temiz rapor: {filename}")

if __name__ == "__main__":
    scanner = SystemInventory()
    scanner.get_python_packages()
    scanner.get_installed_apps()
    for drive in scanner.get_drives():
        scanner.scan_system(drive)
    scanner.save_report()