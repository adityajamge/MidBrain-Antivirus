import sqlite3
import hashlib
import os
import subprocess


# VirusDatabase_db = "_internal\\Databases\\VirusDatabase.db"
# AntivirusAuth_db = "_internal\\Databases\\AntivirusAuth.db"
# FoundThreatsQuarantine_db = "_internal\\Databases\\FoundThreatsQuarantine.db"
# FoundThreats_db = "_internal\\Databases\\FoundThreats.db"

# # Path to your existing database file
# DB_FILE = "_internal\\Databases\\VirusDatabase.db"


VirusDatabase_db = "VirusDatabase.db"
AntivirusAuth_db = "AntivirusAuth.db"
FoundThreatsQuarantine_db = "FoundThreatsQuarantine.db"
FoundThreats_db = "FoundThreats.db"

# Path to your existing database file
DB_FILE = "VirusDatabase.db"

DetectedThreatPath = []
DetectedThreatInfo = []
hash_dict = {}
listToPrint = None
all_files = []
all_files_count = 0
AntivirusIsRunning = True
isRealTimeOn = False

EndSystemScan = False
EndDirectoryScan = False
EndFileScan = False
PauseSystemScan = False
PauseDirectoryScan = False
PauseFileScan = False


def generate_salt(length=16):
    return os.urandom(length).hex()

def hash_password(password, salt):
    # Combine password with salt and hash it
    salted_password = password + salt
    return hashlib.sha256(salted_password.encode()).hexdigest()

# # For storing user registration:
# salt = generate_salt()
# password = "userpassword123"
# hashed_password = hash_password(password, salt)

# # Now store 'hashed_password' and 'salt' in the database


def is_password_set():
    global AntivirusAuth_db
    conn = sqlite3.connect(AntivirusAuth_db)  # Replace with your actual database name
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM Auth")
    result = cursor.fetchone()[0]  # Fetch the count of stored passwords

    conn.close()
    return result > 0  # Returns True if a password exists, otherwise False


connection = sqlite3.connect(DB_FILE, check_same_thread=False)  
cursor = connection.cursor()

import sqlite3

def insert_password_and_security_key(password, security_key, salt):
    global AntivirusAuth_db
    # Establish a connection to the database
    conn = sqlite3.connect(AntivirusAuth_db)
    cursor = conn.cursor()

    # Delete all existing records
    cursor.execute("DELETE FROM Auth")

    # Insert the new password, security key, and salt
    cursor.execute('''
    INSERT INTO Auth (password, security_key, salt)
    VALUES (?, ?, ?)
    ''', (password, security_key, salt))

    # Commit the transaction and close the connection
    conn.commit()
    conn.close()



def sha256_hash(filename):
    global cnt
    try:
        with open(filename, "rb") as f:
            bytes = f.read(65536) 
            return hashlib.sha256(bytes).hexdigest()
    except Exception as e:
        # print(f"Error while scanning file: {filename} - {e}")
        return None

def malware_checker(pathOfFile, hash_set):
    if os.path.isfile(pathOfFile):
        if not pathOfFile.endswith(".quarantine"):
            try:
                hash_malware_check = sha256_hash(pathOfFile)
                if hash_malware_check is None:
                    return False
                if hash_malware_check in hash_set:
                    # print(hash_malware_check)
                    return hash_malware_check
                return False
            except Exception as e:
                return False
        return False

# Function: Load hash codes into a dictionary for faster lookup
def load_hashes():
    cursor.execute("SELECT hashcode, virusinfo FROM hash_codes")
    return {row[0]: row[1] for row in cursor.fetchall()}  # Return a dictionary with hashcode as the key


def save_hashes():
    global hash_dict
    hash_dict = load_hashes()


def quarantine_file(file_path):

    if os.path.exists(file_path):
        file_dir, file_name = os.path.split(file_path)
        base_name, ext = os.path.splitext(file_name)

        new_name = f"{base_name}_quarantine{ext}.locked"
        new_path = os.path.join(file_dir, new_name)

        try:
            # STEP 1: Rename the file (change extension)
            os.rename(file_path, new_path)
            print(f"[✅] Renamed: {file_path} → {new_path}")

            # STEP 2: Remove all permissions (Deny read/write/execute)
            subprocess.run(f'icacls "{new_path}" /deny Everyone:(F)', shell=True, check=True)
            print("[✅] Removed all access permissions.")

            # STEP 3: Hide the file and mark it as a system file
            subprocess.run(f'attrib +H +S "{new_path}"', shell=True, check=True)
            print("[✅] File hidden & set as a system file.")

            # STEP 4: Disable permission inheritance (extra security)
            subprocess.run(f'icacls "{new_path}" /inheritance:r', shell=True, check=True)
            print("[✅] Disabled permission inheritance.")

            return new_path  # Return the new quarantined file path

        except Exception as e:
            print(f"Error during quarantine: {e}")
            return False

def de_quarantine_file(quarantine_path, original_path):

    if os.path.exists(quarantine_path):
        try:
            print("🔓 Attempting to restore access...")

            # STEP 1: Grant full access permissions back to the file
            subprocess.run(f'icacls "{quarantine_path}" /grant Everyone:(F)', shell=True, check=True)
            print("[✅] File permissions restored.")

            # STEP 2: Remove hidden & system attributes
            subprocess.run(f'attrib -H -S "{quarantine_path}"', shell=True, check=True)
            print("[✅] Hidden/System attributes removed.")

            # STEP 3: Decrypt the file (if it was encrypted)
            subprocess.run(f'cipher /D "{quarantine_path}"', shell=True, check=True)
            print("[✅] File decrypted.")

            # STEP 4: Rename back to original name
            os.rename(quarantine_path, original_path)
            print(f"[✅] File restored: {quarantine_path} → {original_path}")

            return True

        except Exception as e:
            print(f"⚠ Error restoring file: {e}")
            return False



def scan_files_in_directory(file_path, hash_dict):
    global DetectedThreatPath
    global DetectedThreatInfo
    global listToPrint

    # for file_path in dir_list:
    virusName = malware_checker(file_path, hash_dict)
    if virusName:
        DetectedThreatInfo.append(f"{hash_dict[virusName]}")
        DetectedThreatPath.append(f"{file_path}")


# Function: File scan using the optimized hash checker
def FileScanFeature(filepath):
    global DetectedThreatPath
    global DetectedThreatInfo
    global hash_dict

    virusName = malware_checker(filepath, hash_dict)
    if virusName:

        DetectedThreatInfo.append(f"{hash_dict[virusName]}")
        DetectedThreatPath.append(f"{filepath}")

        conn = connect_db()
        cursor = conn.cursor()
        process_threats(DetectedThreatPath, DetectedThreatInfo, "File_Scan")

        conn.commit()
        conn.close()
        return True
    return False

def get_quarantined_path(cursor, old_path):
    # Fetch the new path
    cursor.execute("SELECT new_path FROM QuarantinedThreats WHERE old_path = ?", (old_path,))
    result = cursor.fetchone()
    
    if result:
        new_path = result[0]

        # Delete the entry after fetching the new path
        cursor.execute("DELETE FROM QuarantinedThreats WHERE old_path = ?", (old_path,))

        return new_path
    return None



def VirusRemoverBeforeRemover(pathsList):
    conn2 = connect_db2()
    cursor2 = conn2.cursor()
    newPathsList = []

    for i in pathsList:
        new_path = get_quarantined_path(cursor2,i)

        if new_path != None:
            if de_quarantine_file(new_path, i):
                newPathsList.append(i)
    
    VirusRemover(newPathsList)
    conn2.commit()
    conn2.close()

# Function: Virus remover
def VirusRemover(pathsList):
    global DetectedThreatPath
    global DetectedThreatInfo
    for i in pathsList:
        try:
            os.remove(i)
        except Exception as e:
            print(f"Problem while deleting virus: {i} - {e}")

    if DetectedThreatPath:
        print("All Threats Successfully Removed\n")

    DetectedThreatInfo.clear()
    DetectedThreatPath.clear()

# Connect to the database once
def connect_db():
    global FoundThreats_db
    return sqlite3.connect(FoundThreats_db)

def connect_db2():
    global FoundThreatsQuarantine_db
    return sqlite3.connect(FoundThreatsQuarantine_db)

def insert_threat(cursor, path, description, scan_type, cursor2):
    cursor.execute("SELECT * FROM threats WHERE threat_path=?", (path,))
    existing_threats = cursor.fetchall()  # Fetch all rows with the same path
    counter = 0

    if os.path.isfile(path):
        if existing_threats:
            for existing_threat in existing_threats:
                existing_scan_type = existing_threat[3]  # Scan type is the 4th column (index 3)
                if existing_scan_type == scan_type:
                    counter = counter + 1

            if counter == 0:
                    cursor.execute("INSERT INTO threats (threat_path, threat_description, scan_type) VALUES (?, ?, ?)",
                                (path, description, scan_type))
                    # print(f"Threat with path {path} added with new scan type {scan_type}.")
                    return  # Exit after inserting
            # else:
            #     # If no different scan type was found, ignore insertion
            #     print(f"Threat with path {path} already exists with scan type {scan_type}. No action taken.")
        else:
            # If the threat does not exist, insert it directly
            cursor.execute("INSERT INTO threats (threat_path, threat_description, scan_type) VALUES (?, ?, ?)",
                        (path, description, scan_type))
            
            is_quarantine_done = quarantine_file(path)
            if is_quarantine_done != False:
                cursor2.execute("INSERT INTO QuarantinedThreats (old_path, new_path) VALUES (?, ?)", 
                (path, is_quarantine_done))



def process_threats(paths, descriptions,scan_type):
    conn = connect_db()
    cursor = conn.cursor()
    conn2 = connect_db2()
    cursor2 = conn2.cursor()

    # Iterate over all the threats and insert them
    for path, description in zip(paths, descriptions):
        insert_threat(cursor,path,description,scan_type,cursor2)

    conn.commit()
    conn.close()
    conn2.commit()
    conn2.close()


from PySide6 import QtCore
from PySide6.QtCore import Signal
from PySide6.QtCore import QObject, Signal, QThread
from concurrent.futures import ThreadPoolExecutor, as_completed
from PySide6.QtCore import QThread, QMutex, QWaitCondition, Signal
import time

class LoadForFullSystemScanClass(QtCore.QThread):
    def run(self):
        global AntivirusIsRunning
        global all_files
        root_drives = [f"{chr(d)}:/" for d in range(65, 91) if os.path.exists(f"{chr(d)}:/")]
        # List to store all the files to be scanned

        for drive in root_drives:
            if not AntivirusIsRunning:  # Stop before scanning a new drive
                break
            
            dir_list = []
            for dirpath, _, filenames in os.walk(drive):
                if not AntivirusIsRunning:  # Stop scanning immediately if antivirus stops
                    break
                for file in filenames:
                    if not AntivirusIsRunning:
                        break
                    dir_list.append(os.path.join(dirpath, file))

            all_files.extend(dir_list)


class FullSystemScan(QtCore.QThread):
    progress_signal = Signal(int)
    isVirusFound = Signal(bool)
    ThreatCountSignal = Signal(int)
    TotalFilesSignal = Signal(int)

    def __init__(self):
        global all_files
        super().__init__()
        self.dir_list = all_files
        self.paused = False
        self.stopped = False
        self.mutex = QMutex()
        self.condition = QWaitCondition()

    def run(self):
        global hash_dict
        global DetectedThreatPath
        global DetectedThreatInfo
        
        num_cores = os.cpu_count()  # Number of available CPU cores
        max_workers = num_cores - 1 if num_cores < 10 else 9  # Adjust based on cores
        total_files = len(self.dir_list)
        self.TotalFilesSignal.emit(total_files)
        emit_ratio = 0

        if total_files > 100000:
            emit_ratio = max(1, total_files // 1000)
        elif total_files > 10000:
            emit_ratio = max(1, total_files// 300)
        elif total_files > 1000:
            emit_ratio = max(1, total_files // 100)
        else:
            emit_ratio = max(1, total_files // 10)
        self.ctr = 0

        # Parallel processing with real-time signal emission
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {
                executor.submit(scan_files_in_directory, file, hash_dict): file
                for file in self.dir_list
            }
            
            for future in as_completed(futures):
                while self.paused:
                    self.mutex.lock()
                    self.condition.wait(self.mutex)  # Wait until resume
                    self.mutex.unlock()

                if self.stopped:
                    executor.shutdown(wait=False, cancel_futures=True)
                    break

                self.ctr += 1
                if self.ctr % emit_ratio == 0 or self.ctr == total_files:
                    self.progress_signal.emit(self.ctr)  # Emit progress
                    self.ThreatCountSignal.emit(len(DetectedThreatInfo))


        if len(DetectedThreatInfo) > 0:
            self.isVirusFound.emit(True)
            process_threats(DetectedThreatPath, DetectedThreatInfo, "Full_System_Scan")
            DetectedThreatPath.clear()
            DetectedThreatInfo.clear()

        else:
            self.isVirusFound.emit(False)

    def pause(self):
        self.paused = True

    def resume(self):
        self.mutex.lock()
        self.paused = False
        self.condition.wakeAll()
        self.mutex.unlock()

    def stop(self):
        self.stopped = True
        self.resume()  

class DirectoryScan(QtCore.QThread):
    progress_signal = Signal(int)
    isVirusFound = Signal(bool)
    ThreatCountSignal = Signal(int)
    TotalFilesSignal = Signal(int)
    def __init__(self,directory_path):
        super().__init__()
        self.directory_path = directory_path
        self.paused = False
        self.stopped = False
        self.mutex = QMutex()
        self.condition = QWaitCondition()

    def run(self):
        global hash_dict
        global DetectedThreatPath
        global DetectedThreatInfo
        
        self.dir_list = [os.path.join(dirpath, file) for dirpath, _, filenames in os.walk(self.directory_path) for file in filenames]

        num_cores = os.cpu_count()  # Number of available CPU cores
        max_workers = num_cores - 1 if num_cores < 10 else 9  # Adjust based on cores
        total_files = len(self.dir_list)
        self.TotalFilesSignal.emit(total_files)
        emit_ratio = 0
        if total_files > 100000:
            emit_ratio = max(1, total_files // 1000)
        elif total_files > 10000:
            emit_ratio = max(1, total_files// 300)
        elif total_files > 1000:
            emit_ratio = max(1, total_files // 100)
        else:
            emit_ratio = max(1, total_files // 10)
        self.ctr = 0

        # Parallel processing with real-time signal emission
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {
                executor.submit(scan_files_in_directory, file, hash_dict): file
                for file in self.dir_list
            }

            try:

                for future in as_completed(futures):
                    while self.paused:
                        self.condition.wait(self.mutex)
                        self.mutex.unlock()

                    if self.stopped:
                        executor.shutdown(wait=False, cancel_futures=True)
                        break
                    self.ctr += 1
                    if self.ctr % emit_ratio == 0 or self.ctr == total_files:
                        self.progress_signal.emit(self.ctr)  # Emit progress
                        self.ThreatCountSignal.emit(len(DetectedThreatInfo))
            except:
                pass

        if len(DetectedThreatInfo) > 0:
            self.isVirusFound.emit(True)  # Send progress
            process_threats(DetectedThreatPath, DetectedThreatInfo, "Directory_Scan")
            DetectedThreatPath.clear()
            DetectedThreatInfo.clear()
        else:
            self.isVirusFound.emit(False)  # Send progress

    def pause(self):
        self.paused = True

    def resume(self):
        self.mutex.lock()
        self.paused = False
        self.condition.wakeAll()
        self.mutex.unlock()

    def stop(self):
        self.stopped = True
        self.resume()  
    
    # def get_file_list(directory):
    #     file_paths = []
    #     stack = [directory]

    #     while stack:
    #         current_dir = stack.pop()
    #         try:
    #             with os.scandir(current_dir) as entries:
    #                 for entry in entries:
    #                     if entry.is_file():
    #                         file_paths.append(entry.path)
    #                     elif entry.is_dir():
    #                         stack.append(entry.path) 
    #         except PermissionError:
    #             continue  

    #     return file_paths


from PySide6.QtWidgets import QWidget, QHBoxLayout,QVBoxLayout, QFrame, QLabel, QCheckBox  
from PySide6.QtCore import QSize, Qt  
from PySide6.QtGui import QPixmap, QCursor  
from PySide6 import QtCore

class AlertsAndNotificationClass(QtCore.QThread):

    threat_widgets_signal = Signal(list)
    childWidgetToAdd = Signal(int,object)
    def __init__(self, i, flag=None):
        super().__init__()
        self.i = i
        self.flag = flag

        self.threat_widgets0 = []
        self.threat_widgets1 = []
        self.threat_widgets2 = []
        self.threat_widgets3 = []
        self.threat_widgets4 = []
        self.threat_widgets = [self.threat_widgets0,self.threat_widgets1,self.threat_widgets2,self.threat_widgets3,self.threat_widgets4]

    def run(self):
        self.load_threats_from_db(self.flag)

    def fetchThreatsFromDatabase(self, Flag = None):
        conn = connect_db()
        cursor = conn.cursor()

        if Flag == None:
            cursor.execute("SELECT threat_id, threat_path, threat_description, scan_type FROM threats")
            threats = cursor.fetchall() 

        else:
            cursor.execute("SELECT threat_id, threat_path, threat_description, scan_type FROM threats WHERE scan_type = ?", (Flag,))
            threats = cursor.fetchall() 

        conn.close()
        return threats  




    def load_threats_from_db(self, flag=None):
        threats = self.fetchThreatsFromDatabase(flag)

        if not threats:
            self.childWidgetToAdd.emit(0, None)  # Send None, let main thread create widget
        else:
            for index, (threat_id, file_path, virus_name, scan_type) in enumerate(threats):
                self.childWidgetToAdd.emit(index, (threat_id, file_path, virus_name, scan_type))  # Send data only
                QtCore.QThread.msleep(10)

            self.threat_widgets_signal.emit(self.threat_widgets)
            
        

    def create_no_threats_widget(self):
        widget = QWidget()
        widget.setObjectName("no_threats_widget")
        widget.setMinimumWidth(928)
        widget.setMaximumWidth(928)
        widget.setMinimumHeight(400)
        widget.setMaximumHeight(400)

        horizontalLayout = QHBoxLayout(widget)
        horizontalLayout.setSpacing(0)
        horizontalLayout.setContentsMargins(0, 0, 0, 0)

        inner_widget = QWidget(widget)
        inner_widget.setMaximumSize(QSize(400, 200))
        verticalLayout = QVBoxLayout(inner_widget)
        verticalLayout.setSpacing(0)
        verticalLayout.setContentsMargins(0, 0, 0, 0)

        image_widget = QWidget(inner_widget)
        horizontalLayoutImage = QHBoxLayout(image_widget)
        horizontalLayoutImage.setSpacing(0)
        horizontalLayoutImage.setContentsMargins(0, 0, 0, 0)

        frame = QFrame(image_widget)
        frame.setFrameShape(QFrame.StyledPanel)
        frame.setFrameShadow(QFrame.Raised)
        horizontalLayoutFrame = QHBoxLayout(frame)
        horizontalLayoutFrame.setSpacing(0)
        horizontalLayoutFrame.setContentsMargins(0, 0, 0, 0)

        label_image = QLabel(frame)
        label_image.setMinimumSize(QSize(150, 150))
        label_image.setMaximumSize(QSize(150, 150))
        label_image.setPixmap(QPixmap(":/images/resources/images/NotAnyThreats.png"))
        label_image.setScaledContents(True)

        horizontalLayoutFrame.addWidget(label_image)
        horizontalLayoutImage.addWidget(frame)
        verticalLayout.addWidget(image_widget)

        text_widget = QWidget(inner_widget)
        horizontalLayoutText = QHBoxLayout(text_widget)
        horizontalLayoutText.setSpacing(0)
        horizontalLayoutText.setContentsMargins(0, 0, 0, 0)

        frame_text = QFrame(text_widget)
        frame_text.setFrameShape(QFrame.StyledPanel)
        frame_text.setFrameShadow(QFrame.Raised)
        horizontalLayoutFrameText = QHBoxLayout(frame_text)
        horizontalLayoutFrameText.setSpacing(0)
        horizontalLayoutFrameText.setContentsMargins(0, 0, 0, 0)

        label_text = QLabel(frame_text)
        label_text.setText("No Threats Found")
        label_text.setStyleSheet("color: rgb(126, 34, 206);\nfont-weight: bold;\nfont-size: 16px;")
        label_text.setAlignment(Qt.AlignCenter)

        horizontalLayoutFrameText.addWidget(label_text)
        horizontalLayoutText.addWidget(frame_text)
        verticalLayout.addWidget(text_widget)

        horizontalLayout.addWidget(inner_widget)


        return widget

    def create_threat_row(self, threat_id, file_path, virus_name, scan_type):
        threat_row = QWidget()
        threat_row.setObjectName(f"ThreatRow_{threat_id}")
        threat_row.setMinimumSize(QSize(928, 50))
        threat_row.setMaximumSize(QSize(928, 50))

        horizontal_layout = QHBoxLayout(threat_row)
        horizontal_layout.setSpacing(0)
        horizontal_layout.setContentsMargins(0, 0, 0, 0)

        # Checkbox Widget
        checkbox_container = QWidget(threat_row)
        checkbox_container.setMinimumSize(QSize(100, 0))
        checkbox_container.setMaximumSize(QSize(100, 16777215))
        checkbox_layout = QHBoxLayout(checkbox_container)
        checkbox_layout.setSpacing(0)
        checkbox_layout.setContentsMargins(0, 0, 0, 0)
        
        
        checkbox_frame = QFrame(checkbox_container)
        checkbox_frame.setFrameShape(QFrame.StyledPanel)
        checkbox_frame.setFrameShadow(QFrame.Raised)
        checkbox_layout_inner = QHBoxLayout(checkbox_frame)
        checkbox_layout_inner.setSpacing(0)
        checkbox_layout_inner.setContentsMargins(11, 0, 0, 0)

        checkbox = QCheckBox(checkbox_frame)
        checkbox.setMinimumSize(QSize(16, 16))
        checkbox.setMaximumSize(QSize(16, 16))
        checkbox.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        checkbox.setProperty("threat_id", threat_id)  

        checkbox_layout_inner.addWidget(checkbox)
        checkbox_layout.addWidget(checkbox_frame)
        horizontal_layout.addWidget(checkbox_container)

        # Threat Path Widget
        path_widget = QWidget(threat_row)
        path_widget.setMinimumSize(QSize(354, 0))
        path_widget.setMaximumSize(QSize(354, 16777215))
        path_layout = QHBoxLayout(path_widget)
        path_layout.setSpacing(0)
        path_layout.setContentsMargins(0, 0, 0, 0)

        path_frame = QFrame(path_widget)
        path_frame.setFrameShape(QFrame.StyledPanel)
        path_frame.setFrameShadow(QFrame.Raised)
        path_layout_inner = QHBoxLayout(path_frame)
        path_layout_inner.setSpacing(0)
        path_layout_inner.setContentsMargins(11, 0, 11, 0)

        path_label = QLabel(file_path, path_frame)
        path_label.setWordWrap(True)

        path_layout_inner.addWidget(path_label)
        path_layout.addWidget(path_frame)
        horizontal_layout.addWidget(path_widget)

        # Virus Name Widget
        virus_widget = QWidget(threat_row)
        virus_widget.setMinimumSize(QSize(354, 0))
        virus_widget.setMaximumSize(QSize(354, 16777215))
        virus_layout = QHBoxLayout(virus_widget)
        virus_layout.setSpacing(0)
        virus_layout.setContentsMargins(0, 0, 0, 0)

        virus_frame = QFrame(virus_widget)
        virus_frame.setFrameShape(QFrame.StyledPanel)
        virus_frame.setFrameShadow(QFrame.Raised)
        virus_layout_inner = QHBoxLayout(virus_frame)
        virus_layout_inner.setSpacing(0)
        virus_layout_inner.setContentsMargins(-1, 0, -1, 0)

        virus_label = QLabel(virus_name, virus_frame)
        virus_label.setWordWrap(True)

        virus_layout_inner.addWidget(virus_label)
        virus_layout.addWidget(virus_frame)
        horizontal_layout.addWidget(virus_widget)

        # Scan Type Widget
        scan_widget = QWidget(threat_row)
        scan_widget.setMinimumSize(QSize(120, 0))
        scan_widget.setMaximumSize(QSize(120, 16777215))
        scan_layout = QHBoxLayout(scan_widget)
        scan_layout.setSpacing(0)
        scan_layout.setContentsMargins(0, 0, 0, 0)

        scan_frame = QFrame(scan_widget)
        scan_frame.setFrameShape(QFrame.StyledPanel)
        scan_frame.setFrameShadow(QFrame.Raised)
        scan_layout_inner = QHBoxLayout(scan_frame)
        scan_layout_inner.setSpacing(0)
        scan_layout_inner.setContentsMargins(-1, 0, -1, 0)

        scan_label = QLabel(scan_type, scan_frame)

        scan_layout_inner.addWidget(scan_label)
        scan_layout.addWidget(scan_frame)
        horizontal_layout.addWidget(scan_widget)

        
        self.threat_widgets[self.i].append((threat_row, checkbox, threat_id, file_path))


        return threat_row


    

    # Real Time Protection
    
import win32con
import win32file
# End of Imports


# Function: RealTime Implementiob
class RealTimeProtectionClass(QtCore.QThread):
    realTimeThreatFound = Signal(str, str)
    def __init__(self):
        super().__init__()
        self.DetectedThreatPath = []
        self.DetectedThreatInfo = []


    def run(self):
        print("Started")
        self.Real_Time_Protection()
        

    def Real_Time_Protection(self):
        global hash_dict
        PCUsername = os.environ.get('USERNAME').split(" ")[0]

        ActionsPerformed = {
            1: "Created",
            2: "Deleted",
            3: "Updated",
            4: "Renamed to Something",
            5: "Renamed From Something"
        }

        # Paths to Ignore the files changes
        Paths_To_Ignore = [
            "C:\\Users\\" + PCUsername + "\\AppData\\",
            "C:\\Windows\\Prefetch\\",
            "C:\\Windows\\Temp",
            "C:\\$Recycle.Bin",
            "C:\\ProgramData",
            "C:\\Windows\\ServiceState",
            "C:\\Windows\\Logs",
            "C:\\Windows\\ServiceProfiles",
            "C:\\Windows\\System32",
            "C:\\Program Files\\CUAssistant",
            "C:\\Windows\\bootstat.dat",
            "C:\\Users\\" + PCUsername + "\\Recent",
            "C:\\Windows\\appcompat\\pca"
            "C:\\Users\\adity\\Documents\\Projects\\Python Gui"
        ]

        File_List_Directory = 0x0001
        Path_To_Watch = "C:\\"

        hDir = win32file.CreateFile(
            Path_To_Watch,
            File_List_Directory,
            win32con.FILE_SHARE_READ | win32con.FILE_SHARE_WRITE | win32con.FILE_SHARE_DELETE,
            None,
            win32con.OPEN_EXISTING,
            win32con.FILE_FLAG_BACKUP_SEMANTICS,
            None
        )

        last_known_paths = set() 
        global isRealTimeOn 
        global AntivirusIsRunning

        while 1:
            if AntivirusIsRunning:
                if isRealTimeOn:
                    results = win32file.ReadDirectoryChangesW(
                        hDir,
                        1024,
                        True,
                        win32con.FILE_NOTIFY_CHANGE_FILE_NAME |
                        win32con.FILE_NOTIFY_CHANGE_DIR_NAME |
                        win32con.FILE_NOTIFY_CHANGE_ATTRIBUTES |
                        win32con.FILE_NOTIFY_CHANGE_SIZE |
                        win32con.FILE_NOTIFY_CHANGE_LAST_WRITE |
                        win32con.FILE_NOTIFY_CHANGE_SECURITY,
                        None,
                        None
                    )

                    for action, file in results:
                        current_path = os.path.join(Path_To_Watch, file)

                    
                        if any(current_path.startswith(path) for path in Paths_To_Ignore):
                            continue


                        if os.path.exists(current_path):
                            if os.path.isdir(current_path):
                                if current_path not in last_known_paths:
                                    print(f"Some Changes Occured in Directory: {current_path}")
                                    last_known_paths.add(current_path)

                                    VirusInfo = self.scan_dir_for_real_time_scan(current_path, hash_dict)

                                    if(VirusInfo):
                                        pass
                                    
                                    else:
                                        print("No Virus Found in Directory: " + current_path)

                            # For file changes
                            elif os.path.isfile(current_path):
                                if current_path not in last_known_paths:
                                    # print(f"File detected: {current_path}")
                                    
                                    # Checking if file has virus
                                    try:
                                        ResultOfCheckingFile = self.scan_files_in_directory_real_time(current_path,hash_dict)
                                    except:
                                        continue
                                    
                                    if ResultOfCheckingFile != False:
                                            self.DetectedThreatPath.append(current_path)
                                            self.realTimeThreatFound.emit("Threat Detected", current_path) 

                                            if len(self.DetectedThreatInfo) > 0:
                                                process_threats(self.DetectedThreatPath, self.DetectedThreatInfo, "Real_Time_Scan")
                                                self.DetectedThreatPath.clear()
                                                self.DetectedThreatInfo.clear()
                                    
                                    else:
                                            # print("Virus Does Not Found in: " + current_path + "\n")
                                            pass

                                    last_known_paths.add(current_path)
                        else:
                            # If the path no longer exists, it's been deleted
                            if current_path in last_known_paths:
                                # print(f"Deleted: {current_path}")
                                last_known_paths.remove(current_path)
                else:
                    break
            else: 
                break
            
        print("Stopped")

    def scan_files_in_directory_real_time(self,file_path, hash_dict):

        # for file_path in dir_list:
        virusName = malware_checker(file_path, hash_dict)
        if virusName:
            self.DetectedThreatInfo.append(f"{hash_dict[virusName]}")
            self.DetectedThreatPath.append(f"{file_path}")
            return True
        else:
            return False

    

    def scan_dir_for_real_time_scan(self, directory_path, hash_dict):
                
            self.dir_list = [os.path.join(dirpath, file) for dirpath, _, filenames in os.walk(directory_path) for file in filenames]

            num_cores = os.cpu_count()  # Number of available CPU cores
            max_workers = num_cores - 1 if num_cores < 10 else 9  # Adjust based on cores
      
            # Parallel processing with real-time signal emission
            with ThreadPoolExecutor(max_workers=max_workers) as executor:
                futures = {
                    executor.submit(self.scan_files_in_directory_real_time, file, hash_dict): file
                    for file in self.dir_list
                }

            if len(self.DetectedThreatInfo) > 0:
                self.realTimeThreatFound.emit("Threat Detected in Directory", directory_path) 
                process_threats(self.DetectedThreatPath, self.DetectedThreatInfo, "Real_Time_Scan")
                self.DetectedThreatPath.clear()
                self.DetectedThreatInfo.clear()

    # Call the function