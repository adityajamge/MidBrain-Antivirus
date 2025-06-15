import os
import psutil
from PySide6.QtCore import (
    QAbstractAnimation,
    QPropertyAnimation,
    QVariantAnimation,
    QParallelAnimationGroup,
)
from PySide6.QtGui import (
    QIcon,
    QMouseEvent,
    QAction,
)
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QSystemTrayIcon,
    QMenu,
    QFileDialog,
    QGraphicsOpacityEffect
)
import MidBrain_Engine
from MidBrain_GUI import *
# from validateWindow import *
# from time import time
# import validateWindow
from validateWindow import *

class MainWindow3(QMainWindow, Ui_MainWindow3):
    def __init__(self):
        super().__init__()
        self.setupUi(self)  # This initializes the UI
        self.setWindowTitle("MidBrain: Password Setup")
        self.setWindowIcon(QIcon(":/images/resources/images/Logo.png"))
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint)
        self.registerEvents()

    def keep(self,obj):
        self.antivirusWindow = obj

    def registerEvents(self):
        self.pushButton.clicked.connect(self.closeWindow)
        self.pushButton_2.clicked.connect(self.verify_password)
        self.pushButton_3.clicked.connect(lambda: self.stackedWidget.setCurrentIndex(1))
        self.pushButton_4.clicked.connect(self.is_security_key_valid)
        self.pushButton_5.clicked.connect(lambda: self.stackedWidget.setCurrentIndex(0))

    
    def closeWindow(self):
        self.closeAnimation = QPropertyAnimation(self, b"windowOpacity")
        self.closeAnimation.setDuration(100)
        self.closeAnimation.setStartValue(1)
        self.closeAnimation.setEndValue(0)
        self.closeAnimation.finished.connect(self.close)
        self.closeAnimation.start()
        # MidBrain_Engine.AntivirusIsRunning = False

    def is_security_key_valid(self):
        key_ = self.lineEdit_2.text().strip()
        if key_ == "":
            c1 = MainWindow()
            c1.show_message("Empty Security Key", "Please enter the Security Key")
            c1.close()
            del c1
        else:
            if self.is_security_key_valid1(key_):
                    if __name__ == "__main__":
                        self.w = MainWindow2()
                        self.w.show()
                        self.closeWindow()
            else:
                c1 = MainWindow()
                c1.show_message("Wrong Security Key", "Please enter the correct Security Key")
                c1.close()
                del c1



    def is_security_key_valid1(self,entered_key):
        conn = MidBrain_Engine.sqlite3.connect(MidBrain_Engine.AntivirusAuth_db)
        cursor = conn.cursor()
        
        cursor.execute("SELECT security_key FROM Auth LIMIT 1")
        stored_key = cursor.fetchone()
        
        conn.close()
        
        return stored_key is not None and entered_key == stored_key[0]
    

    def verify_password(self):

        password = self.lineEdit.text().strip()
        if password == "":
            c1 = MainWindow()
            c1.show_message("Empty Password", "Please enter the password")
            c1.close()
            del c1
        else:
            if self.verify_password2(password):
                self.antivirusWindow.show()
                
                MidBrain_Engine.AntivirusIsRunning = True
                self.closeWindow()
            else:
                c1 = MainWindow()
                c1.show_message("Wrong Password", "Please enter the correct password")
                c1.close()
                del c1


    def verify_password2(self,entered_password):
        """Check if the entered password matches the stored hashed password."""
        # Connect to the database
        conn = MidBrain_Engine.sqlite3.connect(MidBrain_Engine.AntivirusAuth_db)
        cursor = conn.cursor()

        # Fetch the stored hashed password and salt from the database
        cursor.execute("SELECT password, salt FROM Auth LIMIT 1")  # Assuming only one user
        result = cursor.fetchone()
        conn.close()

        if result:
            stored_hash, salt = result
            # Hash the entered password with the stored salt
            entered_hash = MidBrain_Engine.hash_password(entered_password, salt)
            return entered_hash == stored_hash  # True if password matches, False otherwise
        return False  # No password found in the database


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)  # Setup the UI
        self.setWindowTitle("MidBrain")
        self.setWindowIcon(QIcon(":/images/resources/images/Logo.png"))
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint)
        MidBrain_Engine.save_hashes()
        # self.showFullScreen()

        # Adding All events
        self.registerAllEvents()
        self.makeAnimation()
        self.initSetup()
 
    def initSetup(self):
        # FileScan Variables

        self.indexToChange1 = 0
        self.indexToChange2 = 0
        self.indexToChange3 = 0
        self.indexToChange4 = 1
        self.indexToChange5 = 1
        self.isFileScan = False
        self.isDirectoryScan = False
        self.isFullSystemScan = False
        self.ScanDirectoryThread = None
        self.LoadForFullSystemScanThread = None
        self.LoadForFullSystemScanThreadIsRunning = False
        self.loadForFullSystemScan()
        self.is_dragging = False
        self.offset = QPoint()
        self.isAlertsAndNotification = False
        self.HomeBtn.setStyleSheet("background-color: #d1d5db; font-weight:bold;")


        # AlertsAndNotification
        # self.threat_widgets0 = [] 
        # self.threat_widgets1 = [] 
        # self.threat_widgets2 = [] 
        # self.threat_widgets3 = [] 
        # self.threat_widgets4 = [] 
        self.threat_widgets = []
        self.checkboxes = {}
        self.parentToAdd = None

        self.indexForAlertsAndNotification = 0

        # style
        # self.HomeBtn.setStyleSheet("background-color: #d1d5db; font-weight:bold;")
        # # Apply global style
        # app.setStyleSheet("""
        #     QMessageBox {
        #         background-color: white;
        #     }
        #     QMessageBox QLabel {
        #         color: black;
        #     }
        #     QMessageBox QPushButton {
        #         border: 2px solid rgb(126, 34, 206);
        #         padding: 7px 20px;
        #         border-radius: 17px;
        #         font-weight : bold;
        #         color: rgb(126, 34, 206);
        #     }
        #     QMessageBox QPushButton:hover {
        #         background-color:rgb(126, 34, 206) ;
	    #         color: white;
        #     }
        # """)


        # essentialProcessData
         # System Process to not to kill
        self.essential_processes = [
            "System Idle Process",
            "System",
            "Secure System",
            "Registry",
            "smss.exe",
            "csrss.exe",
            "wininit.exe",
            "services.exe",
            "LsaIso.exe",
            "lsass.exe",
            "winlogon.exe",
            "svchost.exe",
            "fontdrvhost.exe",
            "WUDFHost.exe",
            "IntelCpHDCPSvc.exe",
            "dwm.exe",
            "igfxCUIServiceN.exe",
            "dasHost.exe",
            "spoolsv.exe",
            "wlanext.exe",
            "conhost.exe",
            "DtsApo4Service.exe",
            "OneApp.IGCC.WinService.ex",
            "Intel_PIE_Service.exe",
            "OfficeClickToRun.exe",
            "InfinixService.exe",
            "IntelAudioService.exe",
            "esif_uf.exe",
            "MpDefenderCoreService.exe",
            "MsMpEng.exe",
            "WMIRegistrationService.ex",
            "jhi_service.exe",
            "AggregatorHost.exe",
            "sihost.exe",
            "igfxEMN.exe",
            "taskhostw.exe",
            "explorer.exe",
            "NisSrv.exe",
            "SearchHost.exe",
            "RuntimeBroker.exe",
            "SecurityHealthSystray.exe",
            "SecurityHealthService.exe",
            "SearchIndexer.exe",
            "ApplicationFrameHost.exe",
            "MoUsoCoreWorker.exe",
            "Taskmgr.exe",
            "ctfmon.exe",
            "TextInputHost.exe",
            "StartMenuExperienceHost.e",
            "smartscreen.exe",
            "pet.exe",
            "WmiPrvSE.exe",
            "Widgets.exe",
            "dllhost.exe",
            "OpenConsole.exe",
            "WindowsTerminal.exe",
            "tasklist.exe",
            "OneApp.IGCC.WinService.exe",
            "WMIRegistrationService.exe",
            "MidBrain.exe",
            "SnippingTool.exe",
            "Code.exe",
            "python.exe"
       ]

        # Temp
        self.tray_icon = QSystemTrayIcon(self)

        # Load the icon and ensure it keeps its aspect ratio
        icon = QIcon(":/images/resources/images/Logo.png")  # Path to your icon
        pixmap = icon.pixmap(QSize(64, 64))  # Generate pixmap of the icon
        scaled_pixmap = pixmap.scaled(64, 64, Qt.KeepAspectRatio, Qt.SmoothTransformation)  # Scale to fit without cropping
        # Set the scaled icon to the tray
        self.tray_icon.setIcon(QIcon(scaled_pixmap))
        self.tray_icon.setVisible(True)
        # Show the tray icon with a context menu (optional)
        tray_menu = QMenu(self)
        quit_action = QAction("Quit", self)
        quit_action.triggered.connect(self.close)
        tray_menu.addAction(quit_action)
        self.tray_icon.setContextMenu(tray_menu)


    def loadForFullSystemScanSubFunction(self):
        self.LoadForFullSystemScanThreadIsRunning = False
        MidBrain_Engine.all_files_count = len(MidBrain_Engine.all_files)
        self.label_25.setText(QCoreApplication.translate("MainWindow", str(MidBrain_Engine.all_files_count), None))
        

    def loadForFullSystemScan(self):
        if self.LoadForFullSystemScanThreadIsRunning == False:
            self.LoadForFullSystemScanThreadIsRunning = True
            self.LoadForFullSystemScanThread = MidBrain_Engine.LoadForFullSystemScanClass()
            self.LoadForFullSystemScanThread.finished.connect(self.loadForFullSystemScanSubFunction)
            self.LoadForFullSystemScanThread.start()

    def show_results(self, title, threats):
        result = "\n".join(threats)
        self.tray_icon.showMessage(title, result, QSystemTrayIcon.Information, 3000)  # 3000 ms = 3 seconds

    def show_message(self, title, message):
        # Show simple message in tray
        self.tray_icon.showMessage(title, message, QSystemTrayIcon.Information, 3000)
    
    def FileScan(self):
        if self.isFileScan == False:
            file_path, _ = QFileDialog.getOpenFileName(None, "Select File to Scan")
            if file_path:
                self.isFileScan = True
                self.stackedWidget_4.setCurrentIndex(0)
                if MidBrain_Engine.FileScanFeature(file_path):
                    self.show_results("File Scan Results", MidBrain_Engine.DetectedThreatInfo)
                    self.indexToChange3 = 2
                else:
                    self.show_message("Scan Complete", "No threats found in the selected file.")
                    self.indexToChange3 = 1
                self.changeStackWidget4_1.start()
            self.isFileScan = False
            MidBrain_Engine.DetectedThreatInfo.clear()
            MidBrain_Engine.DetectedThreatPath.clear()
    
    def ScanDirectorySubFunction1(self, scannedFile):
        self.label_32.setText(QCoreApplication.translate("MainWindow", str(scannedFile), None))
        temp = int((scannedFile /  self.totalFiles) * 100)
        self.percent2.setText(QCoreApplication.translate("MainWindow", str(temp) + "%", None))
        QApplication.processEvents()

    def ScanDirectorySubFunction2(self, length_):
        self.totalFiles = length_
        self.label_31.setText(QCoreApplication.translate("MainWindow", str(length_), None))
        QApplication.processEvents()        
    
    def ScanDirectorySubFunction3(self):
        self.label_33.setText(QCoreApplication.translate("MainWindow", str(len(MidBrain_Engine.DetectedThreatInfo)), None))
        QApplication.processEvents()  

    def ScanDirectorySubFunction4(self,result):
        if result:
            self.show_message("File Scan Results", str( len(MidBrain_Engine.DetectedThreatInfo) )+ " threats found")
            self.indexToChange2 = 2
        else:
            self.show_message("Scan Complete", "No threats found in the selected directory.")
            self.indexToChange2 = 1

    def ScanDirectorySubFunction5(self):
        self.isDirectoryScan = False
        self.changeStackWidget3_1.start()

    def DirectoryScan(self):
        if self.isDirectoryScan == False:
            directory_path = QFileDialog.getExistingDirectory(None, "Select Directory to Scan")
            if directory_path:
                self.isDirectoryScan = True
                self.stackedWidget_3.setCurrentIndex(0)
                self.listWidget1.clear()
                self.percent2.setText(QCoreApplication.translate("MainWindow", "0%", None))
                self.label_31.setText(QCoreApplication.translate("MainWindow", "0", None))
                self.label_32.setText(QCoreApplication.translate("MainWindow", "0", None))
                self.label_33.setText(QCoreApplication.translate("MainWindow", "0", None))
                self.horizontalLayout_246.addWidget(self.label_59)
                self.label_59.setText(QCoreApplication.translate("MainWindow", u"Selected Directory: " + directory_path, None))

                self.ScanDirectoryThread = MidBrain_Engine.DirectoryScan(directory_path)
                self.ScanDirectoryThread.progress_signal.connect(self.ScanDirectorySubFunction1) 
                self.ScanDirectoryThread.TotalFilesSignal.connect(self.ScanDirectorySubFunction2) 
                self.ScanDirectoryThread.ThreatCountSignal.connect(self.ScanDirectorySubFunction3) 
                self.ScanDirectoryThread.isVirusFound.connect(self.ScanDirectorySubFunction4) 
                self.ScanDirectoryThread.finished.connect(self.ScanDirectorySubFunction5)
                self.ScanDirectoryThread.start()


    def FullSystemScanSubFunction1(self, scannedFile):
        self.label_26.setText(QCoreApplication.translate("MainWindow", str(scannedFile), None))
        temp = int((scannedFile /  MidBrain_Engine.all_files_count) * 100)
        self.percent1.setText(QCoreApplication.translate("MainWindow", str(temp) + "%", None))
        QApplication.processEvents()    
    
    def FullSystemScanSubFunction3(self):
        self.label_27.setText(QCoreApplication.translate("MainWindow", str(len(MidBrain_Engine.DetectedThreatInfo)), None))
        QApplication.processEvents()  

    def FullSystemScanSubFunction4(self,result):
        if result:
            self.show_message("Full System Scan Results", str( len(MidBrain_Engine.DetectedThreatInfo) )+ " threats found")
            self.indexToChange1 = 2
        else:
            self.show_message("Full System Scan Complete", "No threats found in the your System.")
            self.indexToChange1 = 1

    def FullSystemScanSubFunction5(self):
        self.isFullSystemScan = False
        self.changeStackWidget2_1.start()
        
    def FullSystemScan(self):
        if self.LoadForFullSystemScanThreadIsRunning == False:
            if self.isFullSystemScan == False:
                self.isFullSystemScan = True
                self.stackedWidget_2.setCurrentIndex(0)
                self.percent1.setText(QCoreApplication.translate("MainWindow", "0%", None))
                self.label_26.setText(QCoreApplication.translate("MainWindow", "0", None))
                self.label_27.setText(QCoreApplication.translate("MainWindow", "0", None))
                # Call your backend directory scan function here

                self.FullSystemScanThread = MidBrain_Engine.FullSystemScan()
                self.FullSystemScanThread.progress_signal.connect(self.FullSystemScanSubFunction1) 
                self.FullSystemScanThread.ThreatCountSignal.connect(self.FullSystemScanSubFunction3) 
                self.FullSystemScanThread.isVirusFound.connect(self.FullSystemScanSubFunction4) 
                self.FullSystemScanThread.finished.connect(self.FullSystemScanSubFunction5)
                self.FullSystemScanThread.start()

    def pauseSystemScan(self):
        if self.FullSystemScanThread.paused == False:
            self.FullSystemScanThread.pause()
            icon13 = QIcon()
            icon13.addFile(u":/feather/resources/feather/play-circle.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
            self.pauseScan1.setIcon(icon13)
            self.pauseScan1.setIconSize(QSize(24, 24))

        else:
            self.FullSystemScanThread.resume()
            icon13 = QIcon()
            icon13.addFile(u":/feather/resources/feather/pause-circle.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
            self.pauseScan1.setIcon(icon13)
            self.pauseScan1.setIconSize(QSize(24, 24))
            self.horizontalLayout_136.addWidget(self.pauseScan1)

    
    def endDirectoryScan(self):
        if self.ScanDirectoryThread.stopped == False:
            self.ScanDirectoryThread.stop()

    def pauseDirectoryScan(self):
        if self.ScanDirectoryThread.paused == False:
            self.ScanDirectoryThread.pause()
            icon13 = QIcon()
            icon13.addFile(u":/feather/resources/feather/play-circle.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
            self.pauseScan2.setIcon(icon13)
            self.pauseScan2.setIconSize(QSize(24, 24))

        else:
            self.ScanDirectoryThread.resume()
            icon13 = QIcon()
            icon13.addFile(u":/feather/resources/feather/pause-circle.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
            self.pauseScan2.setIcon(icon13)
            self.pauseScan2.setIconSize(QSize(24, 24))
            self.horizontalLayout_136.addWidget(self.pauseScan1)

    
    def endSystemScan(self):
        if self.FullSystemScanThread.stopped == False:
            self.FullSystemScanThread.stop()

    def mousePressEvent(self, event: QMouseEvent):
        if (event.button() == Qt.LeftButton and self.header.geometry().contains(event.pos())):
            self.is_dragging = True
            self.offset = event.globalPosition().toPoint() - self.pos()

    # Mouse move event to update the window position
    def mouseMoveEvent(self, event: QMouseEvent):
        if self.isCustomMaximized:
            self.isCustomMaximized = False
            self.setGeometry(0, 0, 1175, 728)
            icon1 = QIcon()
            icon1.addFile(u":/feather/resources/feather/chevron-up.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
            self.maximizeBtn.setIcon(icon1)
            self.maximizeBtn.setIconSize(QSize(25, 25))
        if self.is_dragging:
            new_pos = event.globalPosition().toPoint() - self.offset
            self.move(new_pos)

    # Mouse release event to stop 
    def mouseReleaseEvent(self, event: QMouseEvent):
        if event.button() == Qt.LeftButton:
            self.is_dragging = False

    def registerAllEvents(self):
        self.leftMenuEvents()
        self.homePageBtnsEvents()
        self.windowButtonsEvents()
        self.fetchJunkFilesBtn.clicked.connect(self.FetchJunkFiles)
        self.pauseScan4.clicked.connect(self.JunkFileRemover)
        self.pauseScan5.clicked.connect(self.RamBooster)
        self.scanPage3.clicked.connect(self.FileScan)
        self.scanPage2.clicked.connect(self.DirectoryScan)
        self.scanPage1.clicked.connect(self.FullSystemScan)

        self.pauseScan1.clicked.connect(self.pauseSystemScan)
        self.pauseScan2.clicked.connect(self.pauseDirectoryScan)
        # self.pauseScan3.clicked.connect(self.pauseFileScan)

        self.endScan1.clicked.connect(self.endSystemScan)
        self.endScan2.clicked.connect(self.endDirectoryScan)
        self.back5.clicked.connect(lambda: self.stackedWidget_6.setCurrentIndex(0))
        # self.endScan3.clicked.connect(self.endFileScan)

        self.AllThreatsBtn.clicked.connect(lambda: self.changePage2(0))
        self.FullSystemScanThreatsBtn.clicked.connect(lambda: self.changePage2(1))
        self.DirectoryScanThreatsBtn.clicked.connect(lambda: self.changePage2(2))
        self.FileScanThreatsBtn.clicked.connect(lambda: self.changePage2(3))
        self.RealTimeThreatsBtn.clicked.connect(lambda: self.changePage2(4))

        # Alerts and Notification buttons

        self.deleteAllSelectedThreatsBtn1.clicked.connect(self.delete_selected_threats)
        self.deleteAllSelectedThreatsBtn2.clicked.connect(self.delete_selected_threats)
        self.deleteAllSelectedThreatsBtn3.clicked.connect(self.delete_selected_threats)
        self.deleteAllSelectedThreatsBtn4.clicked.connect(self.delete_selected_threats)
        self.deleteAllSelectedThreatsBtn5.clicked.connect(self.delete_selected_threats)


        self.selectAllThreatsBtn1.clicked.connect(self.selectAllThreats)
        self.selectAllThreatsBtn2.clicked.connect(self.selectAllThreats)
        self.selectAllThreatsBtn3.clicked.connect(self.selectAllThreats)
        self.selectAllThreatsBtn4.clicked.connect(self.selectAllThreats)
        self.selectAllThreatsBtn5.clicked.connect(self.selectAllThreats)
        
        self.alertsNNotifications.clicked.connect(lambda: self.changePage(7))

        self.realTimeBtn.clicked.connect(self.startRealTimeProtection)



        self.pushButton_4.clicked.connect(lambda: self.changePage(4))
        self.pushButton_6.clicked.connect(lambda: self.changePage(4))
        self.pushButton_10.clicked.connect(lambda: self.changePage(4))
        self.pushButton_17.clicked.connect(lambda: self.changePage(4))
        self.pushButton_5.clicked.connect(lambda: self.changePage(5))
        self.pushButton_7.clicked.connect(lambda: self.changePage(5))
        self.pushButton_11.clicked.connect(lambda: self.changePage(5))
        self.pushButton_15.clicked.connect(lambda: self.changePage(5))

        self.pushButton_14.clicked.connect(lambda: self.changePage(1))
        self.pushButton_16.clicked.connect(lambda: self.changePage(1))

        self.pushButton.clicked.connect(lambda: self.changePage(7))
        self.pushButton_3.clicked.connect(lambda: self.changePage(7))
        self.pushButton_8.clicked.connect(lambda: self.changePage(7))
        self.pushButton_9.clicked.connect(lambda: self.changePage(7))
        self.pushButton_12.clicked.connect(lambda: self.changePage(7))
        self.pushButton_13.clicked.connect(lambda: self.changePage(7))

    
    def startRealTimeProtection(self):
        if not MidBrain_Engine.isRealTimeOn:
            self.RealTimeProtectionThread = MidBrain_Engine.RealTimeProtectionClass()
            self.RealTimeProtectionThread.realTimeThreatFound.connect(self.show_message)
            MidBrain_Engine.isRealTimeOn = True 
            self.RealTimeProtectionThread.start()
            self.realTimeBtn.setText(QCoreApplication.translate("MainWindow", u"Make it Off", None))
            self.label_55.setText(QCoreApplication.translate("MainWindow", u"Real Time Protection is currenly On", None))
        
        else:
            MidBrain_Engine.isRealTimeOn = False
            self.realTimeBtn.setText(QCoreApplication.translate("MainWindow", u"Make it On", None))
            self.label_55.setText(QCoreApplication.translate("MainWindow", u"Real Time Protection is currenly Off", None))
        
        QApplication.processEvents() 

    
    def windowButtonsEvents(self):
        self.closeBtn.clicked.connect(self.closeWindow)
        self.minimizeBtn.clicked.connect(self.minimizeWindow)
        self.maximizeBtn.clicked.connect(self.maximizeWindow)

    def minimizeWindow(self):
        self.minimizeAnimation.start()

    def afterMinimizeSettings(self):
        self.showMinimized()
        self.setGeometry(self.currentForMinimize)

    def afterMaximizeSettings(self):
        self.currentForMinimize = self.geometry()
        self.minimizeAnimation.setStartValue(self.currentForMinimize)
        self.minimizeAnimation.setEndValue(QRect(self.x(), self.screen().availableGeometry().height(), self.width(), self.height())) 

    def maximizeWindow(self):
        if self.isCustomMaximized:
            self.maximizeAnimation.setDirection(QPropertyAnimation.Backward)
            self.maximizeAnimation.start()
            self.isCustomMaximized = False
            icon1 = QIcon()
            icon1.addFile(u":/feather/resources/feather/chevron-up.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
            self.maximizeBtn.setIcon(icon1)
            self.maximizeBtn.setIconSize(QSize(25, 25))
        else:
            self.maximizeAnimation.setDirection(QPropertyAnimation.Forward)
            self.maximizeAnimation.start()
            self.isCustomMaximized = True
            icon1 = QIcon()
            icon1.addFile(u":/feather/resources/feather/minimize-2.svg", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
            self.maximizeBtn.setIcon(icon1)
            self.maximizeBtn.setIconSize(QSize(25, 25))

        self.maximizeAnimation.finished.connect(self.afterMaximizeSettings)

    def closeWindow(self):
        self.closeAnimation = QPropertyAnimation(self, b"windowOpacity")
        self.closeAnimation.setDuration(100)
        self.closeAnimation.setStartValue(1)
        self.closeAnimation.setEndValue(0)
        self.closeAnimation.finished.connect(self.close)
        self.closeAnimation.start()
        MidBrain_Engine.AntivirusIsRunning = False

    # All Left menu buttons events
    def leftMenuEvents(self):
        self.HomeBtn.clicked.connect(lambda: self.changePage(0))
        self.ScanSystemBtn.clicked.connect(lambda: self.changePage(1))
        self.ScanDirectoryBtn.clicked.connect(lambda: self.changePage(2))
        self.ScanFileBtn.clicked.connect(lambda: self.changePage(3))
        self.JunkFileBtn.clicked.connect(lambda: self.changePage(4))
        self.RamBoostBtn.clicked.connect(lambda: self.changePage(5))
        self.RealTimeBtn.clicked.connect(lambda: self.changePage(6))
        self.menuBtn.clicked.connect(self.toggleLeftMenu)
        self.alertsAndNotificationLeftMenuButton.clicked.connect(lambda: self.changePage(7))

    # Home Page all buttons event
    def homePageBtnsEvents(self):
        self.ScanSystemBtn1.clicked.connect(lambda: self.changePage(1))
        self.ScanDirectoryBtn1.clicked.connect(lambda: self.changePage(2))
        self.ScanFileBtn1.clicked.connect(lambda: self.changePage(3))
        self.JunkFileBtn1.clicked.connect(lambda: self.changePage(4))
        self.RamBoostBtn1.clicked.connect(lambda: self.changePage(5))
        self.RealTimeBtn1.clicked.connect(lambda: self.changePage(6))
        
    def changePage(self, index):
        self.stackedWidget.setCurrentIndex(index)
        self.HomeBtn.setStyleSheet("")
        self.ScanSystemBtn.setStyleSheet("")
        self.ScanDirectoryBtn.setStyleSheet("")
        self.ScanFileBtn.setStyleSheet("")
        self.JunkFileBtn.setStyleSheet("")
        self.RamBoostBtn.setStyleSheet("")
        self.RealTimeBtn.setStyleSheet("")
        self.alertsAndNotificationLeftMenuButton.setStyleSheet("")

        if(index == 0):
            self.HomeBtn.setStyleSheet("background-color: #d1d5db; font-weight:bold;")
        elif(index == 1):
            self.ScanSystemBtn.setStyleSheet("background-color: #d1d5db; font-weight:bold;")
        elif(index == 2):
            self.ScanDirectoryBtn.setStyleSheet("background-color: #d1d5db; font-weight:bold;")
        elif(index == 3):
            self.ScanFileBtn.setStyleSheet("background-color: #d1d5db; font-weight:bold;")
        elif(index == 4):
            self.JunkFileBtn.setStyleSheet("background-color: #d1d5db; font-weight:bold;")
        elif(index == 5):
            self.RamBoostBtn.setStyleSheet("background-color: #d1d5db; font-weight:bold;")
            self.fetchRunningApplications()
        elif(index == 6):
            self.RealTimeBtn.setStyleSheet("background-color: #d1d5db; font-weight:bold;")
        elif(index == 7):
            self.alertsAndNotificationLeftMenuButton.setStyleSheet("background-color: #d1d5db; font-weight:bold;")
            self.openAlertsAndNotification()

    def changePage2(self, index):
        if  self.isAlertsAndNotification == False:
            self.isAlertsAndNotification = True
            self.stackedWidget_7.setCurrentIndex(index)
            self.widget_231.setStyleSheet(u"#widget_231 QPushButton{\n"
    "	border: 2px solid rgb(126, 34, 206);\n"
    "	padding: 7px 10px;\n"
    "	border-radius: 17px;\n"
    "	font-weight : bold;\n"
    "	color: rgb(126, 34, 206);\n"
    "}\n"
    "\n"
    "#widget_231 QPushButton:hover{\n"
    "	background-color:rgb(126, 34, 206) ;\n"
    "	color: white;\n"
    "}")

            if(index == 0):
                self.pageHeading7.setText(QCoreApplication.translate("MainWindow", u"Alerts and Notifications (All Threats)", None))
                # self.load_threats_from_db(self.formLayout,self.widget_248,0)
                self.parentToAdd = self.formLayout
                self.indexForAlertsAndNotification = 0
                self.AlertsAndNotificationThread = MidBrain_Engine.AlertsAndNotificationClass(self.indexForAlertsAndNotification)
                self.AlertsAndNotificationThread.childWidgetToAdd.connect(self.AlertsAndNotificationSubFunction1)
                self.AlertsAndNotificationThread.threat_widgets_signal.connect(self.AlertsAndNotificationSubFunction2) 
                self.AlertsAndNotificationThread.finished.connect(self.AlertsAndNotificationSubFunction3)
                self.removeRows()
                self.threat_widgets.clear()
                self.AlertsAndNotificationThread.start()
            elif(index == 1):
                self.pageHeading7.setText(QCoreApplication.translate("MainWindow", u"Alerts and Notifications (Full System Scan Threats)", None))
                # self.load_threats_from_db(self.formLayout_2,1, "Full_System_Scan")
                self.parentToAdd = self.formLayout_2
                self.indexForAlertsAndNotification = 1
                self.AlertsAndNotificationThread = MidBrain_Engine.AlertsAndNotificationClass(self.indexForAlertsAndNotification,"Full_System_Scan")
                self.AlertsAndNotificationThread.childWidgetToAdd.connect(self.AlertsAndNotificationSubFunction1)
                self.AlertsAndNotificationThread.threat_widgets_signal.connect(self.AlertsAndNotificationSubFunction2) 
                self.AlertsAndNotificationThread.finished.connect(self.AlertsAndNotificationSubFunction3)
                self.removeRows()
                self.threat_widgets.clear()
                self.AlertsAndNotificationThread.start()
            elif(index == 2):
                self.pageHeading7.setText(QCoreApplication.translate("MainWindow", u"Alerts and Notifications (Directory Scan Threats)", None))
                # self.load_threats_from_db(self.formLayout_3,self.widget_264,2, "Directory_Scan")
                self.parentToAdd = self.formLayout_3
                self.indexForAlertsAndNotification = 2
                self.AlertsAndNotificationThread = MidBrain_Engine.AlertsAndNotificationClass(self.indexForAlertsAndNotification,"Directory_Scan")
                self.AlertsAndNotificationThread.childWidgetToAdd.connect(self.AlertsAndNotificationSubFunction1)
                self.AlertsAndNotificationThread.threat_widgets_signal.connect(self.AlertsAndNotificationSubFunction2) 
                self.AlertsAndNotificationThread.finished.connect(self.AlertsAndNotificationSubFunction3)
                self.removeRows()
                self.threat_widgets.clear()
                self.AlertsAndNotificationThread.start()
            elif(index == 3):
                self.pageHeading7.setText(QCoreApplication.translate("MainWindow", u"Alerts and Notifications (File Scan Threats)", None))
                # self.load_threats_from_db(self.formLayout_4,self.widget_265,3, "File_Scan")
                self.parentToAdd = self.formLayout_4
                self.indexForAlertsAndNotification = 3
                self.AlertsAndNotificationThread = MidBrain_Engine.AlertsAndNotificationClass(self.indexForAlertsAndNotification,"File_Scan")
                self.AlertsAndNotificationThread.childWidgetToAdd.connect(self.AlertsAndNotificationSubFunction1)
                self.AlertsAndNotificationThread.threat_widgets_signal.connect(self.AlertsAndNotificationSubFunction2) 
                self.AlertsAndNotificationThread.finished.connect(self.AlertsAndNotificationSubFunction3)
                self.removeRows()
                self.threat_widgets.clear()
                self.AlertsAndNotificationThread.start()
            elif(index == 4):
                self.pageHeading7.setText(QCoreApplication.translate("MainWindow", u"Alerts and Notifications (Real Time Scan Threats)", None))
                # self.load_threats_from_db(self.formLayout_5,self.widget_266,4, "Real_Time_Scan")
                self.parentToAdd = self.formLayout_5
                self.indexForAlertsAndNotification = 4
                self.AlertsAndNotificationThread = MidBrain_Engine.AlertsAndNotificationClass(self.indexForAlertsAndNotification,"Real_Time_Scan")
                self.AlertsAndNotificationThread.childWidgetToAdd.connect(self.AlertsAndNotificationSubFunction1)
                self.AlertsAndNotificationThread.threat_widgets_signal.connect(self.AlertsAndNotificationSubFunction2) 
                self.AlertsAndNotificationThread.finished.connect(self.AlertsAndNotificationSubFunction3)
                self.removeRows()
                self.threat_widgets.clear()
                self.AlertsAndNotificationThread.start()

    def makeAnimation(self):
        self.leftMenuAnimationMake()

        # maximizeAnimation
        self.isCustomMaximized = False
        self.currentForMaximize = QRect(0, 0, 1175, 728)
        self.maximizeAnimation = QPropertyAnimation(self, b"geometry")
        self.maximizeAnimation.setDuration(100)
        self.maximizeAnimation.setStartValue(self.currentForMaximize)
        self.maximizeAnimation.setEndValue(QRect(0, 0, self.screen().availableGeometry().width(), self.screen().availableGeometry().height()))  # Maximize to screen size    

        # minimizeAnimation
        self.currentForMinimize = self.geometry()
        self.minimizeAnimation = QPropertyAnimation(self, b"geometry")
        self.minimizeAnimation.setDuration(100)
        self.minimizeAnimation.setStartValue(self.currentForMinimize)
        self.minimizeAnimation.setEndValue(QRect(self.x(), self.screen().availableGeometry().height(), self.width(), self.height()))  # Minimize to a small height
        self.minimizeAnimation.finished.connect(self.afterMinimizeSettings)  # Minimize window after animation


        # animation for fetching junk files
        self.fetchJunkFilesAnimation1 = QVariantAnimation()
        self.fetchJunkFilesAnimation1.setDuration(1000)
        self.fetchJunkFilesAnimation1.setStartValue(0)
        self.fetchJunkFilesAnimation1.valueChanged.connect(
            lambda value: self.label_45.setText(f"{int(value)}")
        )

        self.fetchJunkFilesAnimation2 = QVariantAnimation()
        self.fetchJunkFilesAnimation2.setDuration(1000)
        self.fetchJunkFilesAnimation2.setStartValue(0.0)
        self.fetchJunkFilesAnimation2.valueChanged.connect(
            lambda value: self.label_46.setText(f"{value:.2f} MB")
        )

        self.fetchJunkFilesAnimationGroup = QParallelAnimationGroup(self)
        self.fetchJunkFilesAnimationGroup.addAnimation(self.fetchJunkFilesAnimation1)
        self.fetchJunkFilesAnimationGroup.addAnimation(self.fetchJunkFilesAnimation2)


        # animation for deleting junk files
        self.deleteJunkFilesAnimation1 = QVariantAnimation()
        self.deleteJunkFilesAnimation1.setDuration(2500)
        self.deleteJunkFilesAnimation1.setKeyValueAt(0,0)
        self.deleteJunkFilesAnimation1.setKeyValueAt(0.25,50)
        self.deleteJunkFilesAnimation1.setKeyValueAt(0.5,60)
        self.deleteJunkFilesAnimation1.setKeyValueAt(0.75,70)
        self.deleteJunkFilesAnimation1.setKeyValueAt(0.95,75)
        self.deleteJunkFilesAnimation1.setKeyValueAt(1,100)
        self.deleteJunkFilesAnimation1.valueChanged.connect(
            lambda value: self.percent4.setText(f"{value}%")
        )

        self.deleteJunkFilesAnimation2 = QVariantAnimation()
        self.deleteJunkFilesAnimation2.setDuration(2500)
        self.deleteJunkFilesAnimation2.valueChanged.connect(
            lambda value: self.label_47.setText(f"{value}")
        )

        self.deleteJunkFilesAnimationGroup = QParallelAnimationGroup(self)
        self.deleteJunkFilesAnimationGroup.addAnimation(self.deleteJunkFilesAnimation1)
        self.deleteJunkFilesAnimationGroup.addAnimation(self.deleteJunkFilesAnimation2)

        self.deleteJunkFilesAnimationGroup.finished.connect(lambda: self.changeStackWidget5_1.start())

        self.opacity_effect10 = QGraphicsOpacityEffect()
        self.opacity_effect11 = QGraphicsOpacityEffect()

        self.opacity_effect10.setOpacity(1.0)
        self.opacity_effect11.setOpacity(1.0)

        self.junkFileRemoverPage1.setGraphicsEffect(self.opacity_effect10)
        self.JunkFileRemoverPage2.setGraphicsEffect(self.opacity_effect11)

        self.changeStackWidget5_1 = QPropertyAnimation(self.opacity_effect10, b'opacity')
        self.changeStackWidget5_1.setDuration(300)
        self.changeStackWidget5_1.setStartValue(1.0)
        self.changeStackWidget5_1.setEndValue(0.0)
        self.changeStackWidget5_1.finished.connect(self.loadForStackWidget5)

        self.changeStackWidget5_2 = QPropertyAnimation(self.opacity_effect11, b'opacity')
        self.changeStackWidget5_2.setDuration(300)
        self.changeStackWidget5_2.setStartValue(0.0)
        self.changeStackWidget5_2.setEndValue(1.0)


        # Ram Booster
        self.RamBoosterAnimation1 = QVariantAnimation()
        self.RamBoosterAnimation1.setDuration(5000)
        self.RamBoosterAnimation1.valueChanged.connect(
            lambda value: (
                self.percent5.setText(f"{value:.2f} GB"),
                self.label_53.setText(f"{value:.2f} GB")
            )
        )

        self.RamBoosterAnimation2 = QVariantAnimation()
        self.RamBoosterAnimation2.setDuration(5000)
        self.RamBoosterAnimation2.valueChanged.connect(
            lambda value: self.label_54.setText(f"{value}")
        )
    
        self.RamBoosterAnimationGroup = QParallelAnimationGroup(self)
        self.RamBoosterAnimationGroup.addAnimation(self.RamBoosterAnimation1)
        self.RamBoosterAnimationGroup.addAnimation(self.RamBoosterAnimation2)


        self.opacity_effect12 = QGraphicsOpacityEffect()
        self.opacity_effect13 = QGraphicsOpacityEffect()

        self.opacity_effect12.setOpacity(1.0)
        self.opacity_effect13.setOpacity(1.0)

        self.RamBoosterPage1.setGraphicsEffect(self.opacity_effect12)
        self.RamBoosterPage2.setGraphicsEffect(self.opacity_effect13)

        self.changeStackWidget6_1 = QPropertyAnimation(self.opacity_effect12, b'opacity')
        self.changeStackWidget6_1.setDuration(300)
        self.changeStackWidget6_1.setStartValue(1.0)
        self.changeStackWidget6_1.setEndValue(0.0)
        self.changeStackWidget6_1.finished.connect(self.loadForStackWidget6)

        self.changeStackWidget6_2 = QPropertyAnimation(self.opacity_effect13, b'opacity')
        self.changeStackWidget6_2.setDuration(300)
        self.changeStackWidget6_2.setStartValue(0.0)
        self.changeStackWidget6_2.setEndValue(1.0)

        self.opacity_effect1 = QGraphicsOpacityEffect()
        self.opacity_effect2 = QGraphicsOpacityEffect()
        self.opacity_effect3 = QGraphicsOpacityEffect()

        self.opacity_effect1.setOpacity(1.0)
        self.opacity_effect2.setOpacity(1.0)
        self.opacity_effect3.setOpacity(1.0)

        self.scanningProcessPage1.setGraphicsEffect(self.opacity_effect1)
        self.everythingLooksGood1.setGraphicsEffect(self.opacity_effect2)
        self.virusFoundPage1.setGraphicsEffect(self.opacity_effect3)

        self.changeStackWidget2_1 = QPropertyAnimation(self.opacity_effect1, b'opacity')
        self.changeStackWidget2_1.setDuration(300)
        self.changeStackWidget2_1.setStartValue(1.0)
        self.changeStackWidget2_1.setEndValue(0.0)
        self.changeStackWidget2_1.finished.connect(self.loadForStackWidget2)

        self.changeStackWidget2_2 = QPropertyAnimation(self.opacity_effect2, b'opacity')
        self.changeStackWidget2_2.setDuration(300)
        self.changeStackWidget2_2.setStartValue(0.0)
        self.changeStackWidget2_2.setEndValue(1.0)

        self.changeStackWidget2_3 = QPropertyAnimation(self.opacity_effect3, b'opacity')
        self.changeStackWidget2_3.setDuration(300)
        self.changeStackWidget2_3.setStartValue(0.0)
        self.changeStackWidget2_3.setEndValue(1.0)

        self.opacity_effect4 = QGraphicsOpacityEffect()
        self.opacity_effect5 = QGraphicsOpacityEffect()
        self.opacity_effect6 = QGraphicsOpacityEffect()

        self.opacity_effect4.setOpacity(1.0)
        self.opacity_effect5.setOpacity(1.0)
        self.opacity_effect6.setOpacity(1.0)

        self.scanningProcessPage2.setGraphicsEffect(self.opacity_effect4)
        self.everythingLooksGood2.setGraphicsEffect(self.opacity_effect5)
        self.Dangerpage2.setGraphicsEffect(self.opacity_effect6)

        self.changeStackWidget3_1 = QPropertyAnimation(self.opacity_effect4, b'opacity')
        self.changeStackWidget3_1.setDuration(300)
        self.changeStackWidget3_1.setStartValue(1.0)
        self.changeStackWidget3_1.setEndValue(0.0)
        self.changeStackWidget3_1.finished.connect(self.loadForStackWidget3)

        self.changeStackWidget3_2 = QPropertyAnimation(self.opacity_effect5, b'opacity')
        self.changeStackWidget3_2.setDuration(300)
        self.changeStackWidget3_2.setStartValue(0.0)
        self.changeStackWidget3_2.setEndValue(1.0)

        self.changeStackWidget3_3 = QPropertyAnimation(self.opacity_effect6, b'opacity')
        self.changeStackWidget3_3.setDuration(300)
        self.changeStackWidget3_3.setStartValue(0.0)
        self.changeStackWidget3_3.setEndValue(1.0)

        self.opacity_effect7 = QGraphicsOpacityEffect()
        self.opacity_effect8 = QGraphicsOpacityEffect()
        self.opacity_effect9 = QGraphicsOpacityEffect()

        self.opacity_effect7.setOpacity(1.0)
        self.opacity_effect8.setOpacity(1.0)
        self.opacity_effect9.setOpacity(1.0)

        self.scanningProcessPage3.setGraphicsEffect(self.opacity_effect7)
        self.everythingLooksGood3.setGraphicsEffect(self.opacity_effect8)
        self.DangerPage3.setGraphicsEffect(self.opacity_effect9)

        self.changeStackWidget4_1 = QPropertyAnimation(self.opacity_effect7, b'opacity')
        self.changeStackWidget4_1.setDuration(300)
        self.changeStackWidget4_1.setStartValue(1.0)
        self.changeStackWidget4_1.setEndValue(0.0)
        self.changeStackWidget4_1.finished.connect(self.loadForStackWidget4)

        self.changeStackWidget4_2 = QPropertyAnimation(self.opacity_effect8, b'opacity')
        self.changeStackWidget4_2.setDuration(300)
        self.changeStackWidget4_2.setStartValue(0.0)
        self.changeStackWidget4_2.setEndValue(1.0)

        self.changeStackWidget4_3 = QPropertyAnimation(self.opacity_effect9, b'opacity')
        self.changeStackWidget4_3.setDuration(300)
        self.changeStackWidget4_3.setStartValue(0.0)
        self.changeStackWidget4_3.setEndValue(1.0)

    def loadForStackWidget2(self):
        if self.indexToChange1 == 1:
            self.changeStackWidget2_2.start()
        else:
            self.changeStackWidget2_3.start()
        self.opacity_effect1.setOpacity(1.0)
        self.stackedWidget_2.setCurrentIndex(self.indexToChange1)

    def loadForStackWidget3(self):
        if self.indexToChange2 == 1:
            self.changeStackWidget3_2.start()
        else:
            self.changeStackWidget3_3.start()
        self.opacity_effect4.setOpacity(1.0)
        self.stackedWidget_3.setCurrentIndex(self.indexToChange2)

    def loadForStackWidget4(self):
        if self.indexToChange3 == 1:
            self.changeStackWidget4_2.start()
        else:
            self.changeStackWidget4_3.start()
        self.opacity_effect7.setOpacity(1.0)
        self.stackedWidget_4.setCurrentIndex(self.indexToChange3)

    def loadForStackWidget5(self):
        self.changeStackWidget5_2.start()
        self.opacity_effect10.setOpacity(1.0)
        self.stackedWidget_5.setCurrentIndex(self.indexToChange4)
        self.show_message("Result", "Junk Files Removed Successfully")

    def loadForStackWidget6(self):
        self.changeStackWidget6_2.start()
        self.opacity_effect12.setOpacity(1.0)
        self.stackedWidget_6.setCurrentIndex(self.indexToChange5)
        self.show_message("Result", "RAM Boosted Successfully")
            
    def leftMenuAnimationMake(self):
        self.leftMenuAnimation1 = QPropertyAnimation(self.leftMenu,b'maximumWidth')
        self.leftMenuAnimation1.setStartValue(40)
        self.leftMenuAnimation1.setEndValue(200)
        self.leftMenuAnimation1.setDuration(150)

    def toggleLeftMenu(self):
        if self.leftMenuAnimation1.state() == QPropertyAnimation.Stopped:

            if self.leftMenu.maximumWidth() == 200:
                self.leftMenuAnimation1.setDirection(QPropertyAnimation.Backward)
            else:
                self.leftMenuAnimation1.setDirection(QPropertyAnimation.Forward)
            self.leftMenuAnimation1.start()

    # Antivirus Backend
    def FetchJunkFiles(self):
        self.percent4.setText("0%")       
        self.PCUsername = os.environ.get('USERNAME').split(" ")[0]
        self.stackedWidget_5.setCurrentIndex(0)
        self.tempFile_list = list()
        self.tempFolder_list = list()
        self.RemovedFilesNDirectories = list()
        self.pathList =  [
            "C:\\Users\\" + self.PCUsername + "\\AppData\\Local\\Temp",
            "C:\\Windows\\Temp",
            "C:\\Windows\\Prefetch",
            "C:\\Users\\" + self.PCUsername + "\\Recent"
        ]

        for path in self.pathList:
            if os.path.exists(path):
                for(dirpath,dirnames,filenames) in os.walk(path):
                    self.tempFile_list += [os.path.join(dirpath,file) for file in filenames]
                    self.tempFolder_list += [os.path.join(dirpath,file) for file in dirnames]
        
        self.totalJunkFileSize = 0 
        for file in self.tempFile_list:
            try:
                self.totalJunkFileSize += os.path.getsize(file)
            except Exception as e:
                print(f"Could not get size for file: {file}. Error: {e}")

        total_size_mb = self.totalJunkFileSize / (1024 * 1024)
        self.totalJunkFiles = len(self.tempFile_list) + len(self.tempFolder_list)
        self.JunkFileRemovedCount = 0
        self.label_47.setText(str(self.JunkFileRemovedCount))
        self.isJunkFileFetch = True

        self.fetchJunkFilesAnimation1.setEndValue(self.totalJunkFiles)
        self.fetchJunkFilesAnimation2.setEndValue(total_size_mb)
        self.fetchJunkFilesAnimationGroup.start()
      
    def JunkFileRemover(self):
        if self.isJunkFileFetch:
            for i in self.tempFile_list:
                try:
                    os.remove(i)
                    self.JunkFileRemovedCount += 1
                    self.RemovedFilesNDirectories.append("Junk File Removed: " + i)
                except Exception as e:
                    # print("\nProblem while deleting file: " + i + "\nProblem: " + str(e))
                    pass
                        
            for i in self.tempFolder_list:
                    try:
                        os.rmdir(i)
                        self.JunkFileRemovedCount += 1
                        self.RemovedFilesNDirectories.append("Junk Directory Removed: " + i)
                    except Exception as e:
                        # print("\nProblem while deleting Folder: " + i + "\nProblem: " + str(e))        
                        pass

            self.tempFile_list.clear()
            self.tempFolder_list.clear()
            num = len(self.RemovedFilesNDirectories)

            self.deleteJunkFilesAnimation2.setKeyValueAt(0,int(0.0 * num))
            self.deleteJunkFilesAnimation2.setKeyValueAt(0.25, int(0.5 * num))
            self.deleteJunkFilesAnimation2.setKeyValueAt(0.5,int(0.6 * num))
            self.deleteJunkFilesAnimation2.setKeyValueAt(0.75, int(0.7 * num))
            self.deleteJunkFilesAnimation2.setKeyValueAt(0.95, int(0.75 * num))
            self.deleteJunkFilesAnimation2.setKeyValueAt(1,int(1.0 * num))

            self.deleteJunkFilesAnimationGroup.start()
            self.isJunkFileFetch = False

    def fetchRunningApplications(self):
        if self.RamBoosterAnimationGroup.state() == QAbstractAnimation.Stopped:
            self.current_PID = os.getpid()
            self.current_processes = psutil.process_iter()

            self.total_memory_used = 0 
            self.processes_to_kill = [] 

            for process in self.current_processes:
                try:
                    proc_name = process.name()
                    proc_pid = process.pid

                    if proc_name.lower() not in (p.lower() for p in self.essential_processes) and proc_pid != self.current_PID:
                        memory_info = process.memory_info()
                        self.total_memory_used += memory_info.rss 

                        self.processes_to_kill.append((process, proc_name, proc_pid, memory_info.rss))

                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    # Process is inaccessible or has been terminated
                    continue
            
            self.runningApplicationSize = self.total_memory_used / (1024 * 1024 * 1024)

            self.RamBoosterAnimation1.setKeyValueAt(0,0 * self.runningApplicationSize )
            self.RamBoosterAnimation1.setKeyValueAt(0.25, 0 * self.runningApplicationSize )
            self.RamBoosterAnimation1.setKeyValueAt(0.30, 0.10 * self.runningApplicationSize )
            self.RamBoosterAnimation1.setKeyValueAt(0.50, 0.40 * self.runningApplicationSize )
            self.RamBoosterAnimation1.setKeyValueAt(0.75, 0.45 * self.runningApplicationSize )
            self.RamBoosterAnimation1.setKeyValueAt(0.95, 0.99 * self.runningApplicationSize )
            self.RamBoosterAnimation1.setKeyValueAt(1, 1 * self.runningApplicationSize )

            self.RamBoosterAnimation2.setKeyValueAt(0, int(0 * len(self.processes_to_kill)) )
            self.RamBoosterAnimation2.setKeyValueAt(0.25,  int(0 * len(self.processes_to_kill)) )
            self.RamBoosterAnimation2.setKeyValueAt(0.30, int(0.10 * len(self.processes_to_kill)) )
            self.RamBoosterAnimation2.setKeyValueAt(0.50,  int(0.40 * len(self.processes_to_kill)) )
            self.RamBoosterAnimation2.setKeyValueAt(0.75, int(0.45 * len(self.processes_to_kill)) )
            self.RamBoosterAnimation2.setKeyValueAt(0.95, int(0.99 *  len(self.processes_to_kill)) )
            self.RamBoosterAnimation2.setKeyValueAt(1,int( 1 *  len(self.processes_to_kill)))
            self.RamBoosterAnimationGroup.setDirection(QAbstractAnimation.Forward)
            self.RamBoosterAnimationGroup.start()
        
    def RamBooster(self):
        if self.RamBoosterAnimationGroup.state() == QAbstractAnimation.Stopped:
            self.RamBoosterAnimationGroup.setDirection(QAbstractAnimation.Backward)
            self.RamBoosterAnimationGroup.start()
            self.RamBoosterAnimationGroup.finished.connect(lambda: self.changeStackWidget6_1.start())
            for process, proc_name, proc_pid, memory_used in self.processes_to_kill:
                try:
                    # print(f"Killing {proc_name} with PID {proc_pid}, Memory Used: {memory_used / (1024 * 1024):.2f} MB")
                    process.kill()
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    continue

    # Database Related Activities
    def removeRows(self):
        while self.parentToAdd.rowCount() > 0:
            self.parentToAdd.removeRow(0)
   
    def openAlertsAndNotification(self):

        # self.closeWindow()
        
        if __name__ == "__main__":
            self.w1 = MainWindow3()
            self.w1.show()
            self.w1.keep(self)
            self.hide()


        if self.isAlertsAndNotification == False:
            self.isAlertsAndNotification = True
            self.pageHeading7.setText(QCoreApplication.translate("MainWindow", u"Alerts and Notifications (All Threats)", None))  
            self.parentToAdd = self.formLayout
            self.indexForAlertsAndNotification = 0
            self.stackedWidget_7.setCurrentIndex(0)
            self.parentToAdd = self.formLayout
            self.AlertsAndNotificationThread = MidBrain_Engine.AlertsAndNotificationClass(0)
            self.AlertsAndNotificationThread.childWidgetToAdd.connect(self.AlertsAndNotificationSubFunction1)
            self.AlertsAndNotificationThread.threat_widgets_signal.connect(self.AlertsAndNotificationSubFunction2) 
            self.AlertsAndNotificationThread.finished.connect(self.AlertsAndNotificationSubFunction3)
            self.removeRows()
            self.threat_widgets.clear()
            self.AlertsAndNotificationThread.start()

    def AlertsAndNotificationSubFunction1(self, index, data):
        if data is None:
            widget = self.AlertsAndNotificationThread.create_no_threats_widget()  # Create widget in main thread
        else:
            threat_id, file_path, virus_name, scan_type = data
            widget = self.AlertsAndNotificationThread.create_threat_row(threat_id, file_path, virus_name, scan_type)  # Create widget in main thread

        self.parentToAdd.setWidget(index, QFormLayout.LabelRole, widget)  # Safe because widget is created in main thread

    def AlertsAndNotificationSubFunction2(self,__list):
        self.threat_widgets=__list
    
    def AlertsAndNotificationSubFunction3(self):
        self.isAlertsAndNotification = False
    
    def delete_selected_threats(self):
        selected_file_paths = set() 
        updated_widgets = []  

        for threat_list in self.threat_widgets:
            for widget, checkbox, threat_id, filePath in threat_list:
                if checkbox.isChecked():  
                    selected_file_paths.add(filePath)

        for threat_list in self.threat_widgets:
            temp_list = []
            for widget, checkbox, threat_id, filePath in threat_list:
                if filePath in selected_file_paths:
                    widget.setParent(None)
                    widget.deleteLater()
                else:
                    temp_list.append((widget, checkbox, threat_id, filePath))
            updated_widgets.append(temp_list)
        self.threat_widgets = updated_widgets  
        if selected_file_paths:
            self.delete_threats_from_db(list(selected_file_paths))
        QApplication.processEvents() 

    def delete_threats_from_db(self, filePath):
            conn = MidBrain_Engine.connect_db()
            cursor = conn.cursor()
            query = f"DELETE FROM threats WHERE threat_path IN ({','.join('?' * len(filePath))})"
            cursor.execute(query, filePath)
            MidBrain_Engine.VirusRemoverBeforeRemover(filePath)
            conn.commit()
            conn.close()

    def selectAllThreats(self):
        for i in range(len(self.threat_widgets)):
            for widget, checkbox, threat_id,file_path in self.threat_widgets[i]:
                checkbox.setChecked(True)



from passwordWindow import *
import re
import random
import string


class MainWindow2(QMainWindow, Ui_MainWindow2): 
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle("MidBrain: Password Setup")
        self.setWindowIcon(QIcon(":/images/resources/images/Logo.png"))
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint)
        self.registerEvents()
    
    def closeWindow(self):
        self.closeAnimation = QPropertyAnimation(self, b"windowOpacity")
        self.closeAnimation.setDuration(100)
        self.closeAnimation.setStartValue(1)
        self.closeAnimation.setEndValue(0)
        self.closeAnimation.finished.connect(self.close)
        self.closeAnimation.start()
        MidBrain_Engine.AntivirusIsRunning = False


    def registerEvents(self):
        self.setMyPassword.clicked.connect(self.setPasswordFunction)
        self.pushButton_2.clicked.connect(self.openMidBrain)
        self.pushButton.clicked.connect(self.closeWindow)
    
    def is_valid_password(self,password):
        pattern = r"^(?=.*[A-Z])(?=.*[a-z])(?=.*\d)(?=.*[@$!%*?&])[A-Za-z\d@$!%*?&]{8,}$"
        return bool(re.match(pattern, password))
    


    def generate_security_key(self):
        characters = string.ascii_letters + string.digits + string.punctuation
        security_key = ''.join(random.choices(characters, k=20))
        return security_key


    def setPasswordFunction(self):
        pass1 = str(self.lineEdit.text()).strip()
        pass2 = str(self.lineEdit_2.text()).strip()

        if pass1 == "" or pass2 == "":
            c1 = MainWindow()
            c1.show_message("Error", "Enter Password.")
            c1.close()
            del c1
        
        else:

            if not pass1 == pass2:
                c1 = MainWindow()
                c1.show_message("Error", "New password and confirm password do not match. Please try again.")
                c1.close()
                del c1

            else:
                if self.is_valid_password(pass1):
                    self.stackedWidget.setCurrentIndex(1)
                    key = self.generate_security_key()
                    self.label_6.setText(key)
                    salt = MidBrain_Engine.generate_salt()
                    password = MidBrain_Engine.hash_password(pass1,salt)
                    MidBrain_Engine.insert_password_and_security_key(password, key, salt)
                else:
                    c1 = MainWindow()
                    c1.show_message("Error", "Use at least 8 characters with an uppercase, a lowercase, a number, and a special character.")
                    c1.close()
                    del c1

    def openMidBrain(self):
        if self.checkBox.isChecked():
            if __name__ == "__main__":
                
                MidBrain_Engine.AntivirusIsRunning = True
                window2 = MainWindow()
                window2.show()
            self.closeWindow()
        else:
            c1 = MainWindow()
            c1.show_message("Warning", "Please select \"I have securely saved my security key.\"")
            c1.close()
            del c1

if not MidBrain_Engine.is_password_set():
    if __name__ == "__main__":
        
        MidBrain_Engine.AntivirusIsRunning = True
        app = QApplication([])
        window = MainWindow2()
        window.show()
        app.exec()  
else:
    # For login window
    if __name__ == "__main__":
        MidBrain_Engine.AntivirusIsRunning = True
        app = QApplication([])
        window = MainWindow()
        window.show()
        app.exec()  
