import sys
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QFrame, QVBoxLayout,
                             QHBoxLayout, QProgressBar)
from PyQt5.QtCore import Qt, QTimer, QCoreApplication, QRect
from PyQt5.QtGui import QPixmap, QFont, QGuiApplication


class SplashScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Center window on screen
        screen = QGuiApplication.primaryScreen().availableGeometry()
        width, height = 850, 300
        x = (screen.width() - width) // 2
        y = (screen.height() - height) // 2
        self.setGeometry(QRect(x, y, width, height))

        self.initUI(width, height)
        self.timer_init()

    def initUI(self, width, height):
        # --- Main container (whole splash screen) ---
        main_frame = QFrame(self)
        main_frame.setStyleSheet("background-color: #f7f7f7; border-radius: 12px;")
        main_frame.setFixedSize(width, height)

        # Vertical layout: content (text+image) + progress bar
        root_layout = QVBoxLayout(main_frame)
        root_layout.setContentsMargins(15, 15, 15, 15)
        root_layout.setSpacing(10)

        # Horizontal split (left text, right image)
        content_layout = QHBoxLayout()
        content_layout.setSpacing(20)

        # --- Left Panel (Text info) ---
        left_layout = QVBoxLayout()
        left_layout.setSpacing(12)
        left_layout.setContentsMargins(0, 0, 0, 0)

        # Logo + Title
        logo_label = QLabel()
        logo_label.setPixmap(QPixmap("logo.png").scaled(40, 40, Qt.KeepAspectRatio, Qt.SmoothTransformation))

        title_label = QLabel("Gas Leakage Monitoring Dashboard")
        title_label.setFont(QFont("Arial", 16, QFont.Bold))
        title_label.setStyleSheet("color: #222;")

        logo_title_layout = QHBoxLayout()
        logo_title_layout.addWidget(logo_label)
        logo_title_layout.addSpacing(8)
        logo_title_layout.addWidget(title_label)
        logo_title_layout.addStretch()
        left_layout.addLayout(logo_title_layout)

        # Status label
        self.status_label = QLabel("Initializing sensors...")
        self.status_label.setFont(QFont("Arial", 11))
        self.status_label.setStyleSheet("color: #000;")
        left_layout.addWidget(self.status_label)

        # Description
        desc_label = QLabel(
            "Our real-time monitoring system ensures workplace safety by continuously detecting hazardous gas leaks and providing instant alerts. With intelligent data insights and seamless protection, it minimizes risks, safeguards workers, and creates a safer, more reliable industrial environment." \
          
            
            "© 2025 Thilac R. All rights reserved."
        )
        desc_label.setWordWrap(True)
        desc_label.setFont(QFont("Arial", 10))
        desc_label.setStyleSheet("color: #444;")
        left_layout.addWidget(desc_label)

        left_layout.addStretch()

        # --- Right Panel (Image, same screen, no background box) ---
        self.image_label = QLabel()
        image_path = "loading_image.jpg"  # Replace with your loading graphic
        pixmap = QPixmap(image_path).scaled(280, 250, Qt.KeepAspectRatio, Qt.SmoothTransformation)
        self.image_label.setPixmap(pixmap)
        self.image_label.setAlignment(Qt.AlignCenter)

        # Add both sections
        content_layout.addLayout(left_layout, stretch=2)
        content_layout.addWidget(self.image_label, stretch=3)

        # --- Progress Bar at bottom ---
        self.progress_bar = QProgressBar()
        self.progress_bar.setFixedHeight(18)
        self.progress_bar.setStyleSheet("""
            QProgressBar {
                border: 1px solid #444;
                border-radius: 6px;
                background-color: #2e2e2e;
                text-align: center;
                color: #fff;
            }
            QProgressBar::chunk {
                background-color: #00c853;
                width: 1px;
            }
        """)

        # Add layouts to root
        root_layout.addLayout(content_layout, stretch=1)
        root_layout.addWidget(self.progress_bar)

        self.setLayout(root_layout)

    def timer_init(self):
        self.loading_step = 0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_loading)
        self.timer.start(100)

    def update_loading(self):
        messages = [
            "Initializing sensors...",
            "Loading monitoring modules...",
            "Connecting to database...",
            "Starting data streams...",
            "Finalizing dashboard...",
            "Ready!"
        ]
        self.loading_step += 1
        if self.loading_step <= 100:
            self.progress_bar.setValue(self.loading_step)
            if self.loading_step % 20 == 0:
                idx = (self.loading_step // 20) - 1
                if idx < len(messages):
                    self.status_label.setText(messages[idx])
        else:
            self.timer.stop()
            self.close()


if __name__ == '__main__':
    QCoreApplication.setAttribute(Qt.AA_EnableHighDpiScaling)
    app = QApplication(sys.argv)
    splash = SplashScreen()
    splash.show()
    sys.exit(app.exec_())
