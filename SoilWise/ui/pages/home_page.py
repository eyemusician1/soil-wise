"""
SoilWise - Enhanced Home Page Design
Enhanced version with modern Quick Actions and Overview sections
"""

from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QLabel, QScrollArea, QFrame, 
                               QGridLayout, QPushButton, QGraphicsDropShadowEffect)
from PySide6.QtCore import Qt, Signal, QPropertyAnimation, QEasingCurve, QRect, Property
from PySide6.QtGui import QFont, QColor, QPalette
import sys
from database.db_manager import DatabaseManager



class EnhancedStatCard(QFrame):
    """Enhanced statistics card with animated hover effects"""
    
    def __init__(self, icon, title, value, accent_color, parent=None):
        super().__init__(parent)
        self.value_label = None
        self._accent_color = accent_color
        self._scale = 1.0
        self.init_ui(icon, title, value)
        
    def init_ui(self, icon, title, value):
        """Initialize card UI"""
        self.setFixedHeight(220)
        self.setStyleSheet(f"""
            EnhancedStatCard {{
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #ffffff, stop:0.3 #fafcfa, stop:1 #f3f8f3);
                border-radius: 18px;
                border: 1px solid #e8f0e9;
            }}
            EnhancedStatCard:hover {{
                border: 2px solid {self._accent_color};
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #ffffff, stop:0.3 #f5fbf5, stop:1 #eaf4ea);
            }}
        """)
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(40)
        shadow.setXOffset(0)
        shadow.setYOffset(10)
        shadow.setColor(QColor(0, 0, 0, 30))
        self.setGraphicsEffect(shadow)
        
        layout = QVBoxLayout(self)
        layout.setContentsMargins(28, 32, 28, 32)
        layout.setSpacing(0)
        layout.setAlignment(Qt.AlignCenter)

        
        icon_container = QFrame()
        icon_container.setFixedSize(64, 64)
        icon_container.setStyleSheet(f"""
            QFrame {{
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 {self._accent_color}40, stop:0.5 {self._accent_color}25, stop:1 {self._accent_color}10);
                border-radius: 32px;
                border: 2.5px solid {self._accent_color}35;
            }}
        """)
        
        icon_shadow = QGraphicsDropShadowEffect()
        icon_shadow.setBlurRadius(15)
        icon_shadow.setXOffset(0)
        icon_shadow.setYOffset(4)
        icon_shadow.setColor(QColor(0, 0, 0, 15))
        icon_container.setGraphicsEffect(icon_shadow)
        
        icon_layout = QVBoxLayout(icon_container)
        icon_layout.setContentsMargins(0, 0, 0, 0)
        icon_layout.setAlignment(Qt.AlignCenter)
        
        icon_label = QLabel(icon)
        icon_label.setStyleSheet(f"""
            font-size: 32px;
            color: {self._accent_color};
            background: transparent;
            border: none;
            padding: 0px;
            font-weight: 800;
        """)
        icon_label.setAlignment(Qt.AlignCenter)
        icon_layout.addWidget(icon_label)
        
        layout.addWidget(icon_container, 0, Qt.AlignCenter)
        layout.addSpacing(24)
        
        # Title
        title_label = QLabel(title)
        title_label.setStyleSheet("""
            color: #475569;
            font-size: 13px;
            font-weight: 700;
            letter-spacing: 0.8px;
            text-transform: uppercase;
            background: transparent;
            border: none;
            padding: 0px;
        """)
        title_label.setFixedHeight(18)
        title_label.setAlignment(Qt.AlignCenter) 
        title_label.setWordWrap(False)
        layout.addWidget(title_label, 0, Qt.AlignCenter) 
        layout.addSpacing(14)

        # Value
        self.value_label = QLabel(value) 

        # Then set the stylesheet
        self.value_label.setStyleSheet(f"""
            color: #1e293b;
            font-size: 36px;
            font-weight: 900;
            background: transparent;
            border: none;
            padding: 0px;
            letter-spacing: -1px;
        """)
        self.value_label.setAlignment(Qt.AlignCenter)  
        layout.addWidget(self.value_label, 0, Qt.AlignCenter)  

        
    def update_value(self, value):
        """Update card value"""
        if self.value_label:
            self.value_label.setText(value)
    
    def enterEvent(self, event):
        """Handle mouse enter for hover effect"""
        super().enterEvent(event)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(55)
        shadow.setXOffset(0)
        shadow.setYOffset(18)
        shadow.setColor(QColor(0, 0, 0, 45))
        self.setGraphicsEffect(shadow)
    
    def leaveEvent(self, event):
        """Handle mouse leave"""
        super().leaveEvent(event)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(40)
        shadow.setXOffset(0)
        shadow.setYOffset(10)
        shadow.setColor(QColor(0, 0, 0, 30))
        self.setGraphicsEffect(shadow)


class EnhancedActionButton(QPushButton):
    """Enhanced action button with advanced hover effects and animations"""
    
    def __init__(self, text, icon, primary=False, secondary=False, parent=None):
        super().__init__(parent)
        self.setText(f"{icon}  {text}")
        self.setCursor(Qt.PointingHandCursor)
        self.setMinimumHeight(85)
        self._is_primary = primary
        self._is_secondary = secondary
        
        if primary:
            self.setStyleSheet("""
                QPushButton {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                        stop:0 #5a9d5e, stop:0.5 #6eb172, stop:1 #7fbc83);
                    color: white;
                    border: 2px solid rgba(255, 255, 255, 0.25);
                    border-radius: 16px;
                    font-size: 18px;
                    font-weight: 700;
                    padding: 28px 36px;
                    text-align: left;
                    letter-spacing: 0.4px;
                }
                QPushButton:hover {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                        stop:0 #4a8c4d, stop:1 #5da061);
                    border: 2px solid rgba(255, 255, 255, 0.4);
                }
                QPushButton:pressed {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                        stop:0 #3a7c3d, stop:1 #4d9051);
                }
            """)
        elif secondary:
            self.setStyleSheet("""
                QPushButton {
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                        stop:0 #e8f4e8, stop:1 #d8ecd9);
                    color: #3d6a3e;
                    border: 2.5px solid #c4dec5;
                    border-radius: 16px;
                    font-size: 18px;
                    font-weight: 700;
                    padding: 28px 36px;
                    text-align: left;
                    letter-spacing: 0.4px;
                }
                QPushButton:hover {
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                        stop:0 #d0ecd1, stop:1 #c0e2c1);
                    border: 2.5px solid #5a9d5e;
                    color: #2d5a2e;
                }
                QPushButton:pressed {
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                        stop:0 #c0e2c1, stop:1 #b0d8b1);
                    border: 2.5px solid #4a8c4d;
                }
            """)
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(32)
        shadow.setXOffset(0)
        shadow.setYOffset(8)
        shadow.setColor(QColor(0, 0, 0, 25))
        self.setGraphicsEffect(shadow)
    
    def enterEvent(self, event):
        """Enhanced hover effect with shadow animation"""
        super().enterEvent(event)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(48)
        shadow.setXOffset(0)
        shadow.setYOffset(18)
        shadow.setColor(QColor(0, 0, 0, 40))
        self.setGraphicsEffect(shadow)
    
    def leaveEvent(self, event):
        """Reset shadow on mouse leave"""
        super().leaveEvent(event)
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(32)
        shadow.setXOffset(0)
        shadow.setYOffset(8)
        shadow.setColor(QColor(0, 0, 0, 25))
        self.setGraphicsEffect(shadow)
    
class UserGuideDialog(QWidget):
    """Clean and simple user guide dialog"""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("SoilWise User Guide")
        self.setWindowFlags(Qt.Window | Qt.WindowCloseButtonHint)
        self.setMinimumSize(900, 700)
        self.init_ui()

    def init_ui(self):
        """Initialize the user guide interface"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # Header section
        header = self.create_header()
        layout.addWidget(header)

        # Content area with scroll
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("QScrollArea { background: #fafcfa; border: none; }")

        content = QWidget()
        content.setStyleSheet("background: #fafcfa;")
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(40, 40, 40, 40)
        content_layout.setSpacing(30)

        # Add guide sections
        content_layout.addWidget(self.create_step_section(
            "1", "Enter Soil Data/Import from Excel",
            "Start by entering your soil parameters including pH, texture, drainage, and other physical and chemical properties.",
            [
                "Navigate to 'Soil Data Input' page",
                "Select your target crop from the dropdown",
                "Fill in all required soil parameters",
                "For seasonal crops, select the growing season",
                "Click 'Save Data' to store your inputs",

                "You can also use the import",
                "Before you can import, download the template first and fill up in Excel",
                "Then after filling up the form, save it and import it from there"
            ]
        ))

        content_layout.addWidget(self.create_step_section(
            "2", "Run Crop Evaluation",
            "Evaluate how suitable your soil is for the selected crop using our advanced suitability analysis.",
            [
                "After entering soil data, click 'Run Analysis'",
                "System evaluates soil against crop requirements",
                "Review the Land Suitability Index (LSI)",
                "Check classification: S1 (Highly Suitable) to N (Not Suitable)",
                "Identify limiting factors affecting suitability"
            ]
        ))

        content_layout.addWidget(self.create_step_section(
            "3", "View Results",
            "Analyze detailed evaluation results with visual charts and recommendations.",
            [
                "View suitability classification and LSI score",
                "See parameter-by-parameter breakdown",
                "Identify which factors limit crop growth",
                "Review radar charts showing parameter ratings",
                "Get recommendations for soil improvement"
            ]
        ))

        content_layout.addWidget(self.create_step_section(
            "4", "Generate Reports",
            "Create professional PDF reports for documentation and sharing.",
            [
                "Navigate to 'Reports' page",
                "Select from your evaluation history",
                "Click 'Generate Excel Report'",
                "Report includes all evaluation details",
                "Save or print for stakeholders"
            ]
        ))

        content_layout.addWidget(self.create_step_section(
            "5", "View History",
            "Access your past evaluations and compare results over time.",
            [
                "Go to 'Evaluation History' page",
                "Browse all previous evaluations",
                "Filter by crop, date, or classification",
                "Delete outdated records if needed",
                "Export data to Excel for further analysis"
            ]
        ))

        # Tips section
        content_layout.addWidget(self.create_tips_section())

        content_layout.addStretch()

        scroll.setWidget(content)
        layout.addWidget(scroll)

        # Footer with close button
        footer = self.create_footer()
        layout.addWidget(footer)

    def create_header(self):
       
        header = QFrame()
        header.setFixedHeight(140)
        header.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #5a9d5e, stop:1 #7fbc83);
                border: none;
            }
        """)
        
        layout = QVBoxLayout(header)
        layout.setContentsMargins(50, 0, 50, 0)
        layout.setSpacing(10)
        layout.setAlignment(Qt.AlignVCenter)  # Center content vertically
        
        # Title
        title = QLabel("SoilWise User Guide")
        title.setStyleSheet("""
            color: white;
            font-size: 36px;
            font-weight: 900;
            letter-spacing: -0.8px;
        """)
        title.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        
        # Subtitle
        subtitle = QLabel("Learn how to use SoilWise for crop suitability evaluation")
        subtitle.setStyleSheet("""
            color: rgba(255, 255, 255, 0.95);
            font-size: 16px;
            font-weight: 500;
            letter-spacing: 0.2px;
        """)
        subtitle.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        
        layout.addWidget(title)
        layout.addWidget(subtitle)
        
        return header


    def create_step_section(self, number, title, description, steps):
        """Create a step section card - borderless, clean"""
        card = QFrame()
        # REMOVED BORDER - clean background only
        card.setStyleSheet("""
            QFrame {
                background: white;
                border-radius: 12px;
                border: none;
            }
        """)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setXOffset(0)
        shadow.setYOffset(6)
        shadow.setColor(QColor(0, 0, 0, 10))
        card.setGraphicsEffect(shadow)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(32, 28, 32, 28)
        layout.setSpacing(16)

        # Header with number badge
        header_layout = QHBoxLayout()
        header_layout.setSpacing(16)

        # Number badge - clean circle
        badge = QLabel(number)
        badge.setFixedSize(50, 50)
        badge.setAlignment(Qt.AlignCenter)
        badge.setStyleSheet("""
            background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                stop:0 #5a9d5e, stop:1 #7fbc83);
            color: white;
            font-size: 24px;
            font-weight: 900;
            border-radius: 25px;
        """)

        # Title and description
        text_layout = QVBoxLayout()
        text_layout.setSpacing(6)

        title_label = QLabel(title)
        title_label.setStyleSheet("""
            color: #1e293b;
            font-size: 22px;
            font-weight: 800;
        """)

        desc_label = QLabel(description)
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("""
            color: #64748b;
            font-size: 14px;
            font-weight: 500;
            line-height: 22px;
        """)

        text_layout.addWidget(title_label)
        text_layout.addWidget(desc_label)

        header_layout.addWidget(badge)
        header_layout.addLayout(text_layout, 1)

        layout.addLayout(header_layout)

        # Subtle divider
        divider = QFrame()
        divider.setFixedHeight(1)
        divider.setStyleSheet("background: #f0f0f0;")
        layout.addWidget(divider)

        # Steps list
        for step in steps:
            step_widget = self.create_step_item(step)
            layout.addWidget(step_widget)

        return card

    def create_step_item(self, text):
        """Create a single step item - simple bullet"""
        container = QWidget()
        container.setStyleSheet("background: transparent;")

        layout = QHBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(12)

        # Simple bullet point - no emoji
        bullet = QLabel("•")
        bullet.setStyleSheet("""
            color: #5a9d5e;
            font-size: 20px;
            font-weight: 700;
        """)
        bullet.setFixedWidth(20)

        # Step text
        label = QLabel(text)
        label.setWordWrap(True)
        label.setStyleSheet("""
            color: #334155;
            font-size: 14px;
            font-weight: 500;
            line-height: 24px;
        """)

        layout.addWidget(bullet)
        layout.addWidget(label, 1)

        return container

    def create_tips_section(self):
        """Create tips section - clean yellow background"""
        card = QFrame()
        # REMOVED BORDER
        card.setStyleSheet("""
            QFrame {
                background: #fffbf0;
                border-radius: 12px;
                border: none;
            }
        """)

        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(20)
        shadow.setXOffset(0)
        shadow.setYOffset(6)
        shadow.setColor(QColor(0, 0, 0, 10))
        card.setGraphicsEffect(shadow)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(32, 28, 32, 28)
        layout.setSpacing(16)

        # Header - no emoji
        header = QLabel("Tips & Best Practices")
        header.setStyleSheet("""
            color: #7d5a00;
            font-size: 22px;
            font-weight: 800;
        """)
        layout.addWidget(header)

        # Tips
        tips = [
            "Always select the correct season for seasonal crops (Tomato, Cabbage, Maize, etc.)",
            "Ensure all soil parameters are accurately measured for reliable results",
            "Save your data before running evaluations to track changes over time",
            "Review limiting factors to understand what improvements are needed",
            "Generate PDF reports for sharing with agricultural extension workers"
        ]

        for tip in tips:
            tip_widget = QWidget()
            tip_layout = QHBoxLayout(tip_widget)
            tip_layout.setContentsMargins(0, 0, 0, 0)
            tip_layout.setSpacing(12)

            # Simple bullet - no emoji
            icon = QLabel("•")
            icon.setStyleSheet("color: #7d5a00; font-size: 16px; font-weight: 700;")
            icon.setFixedWidth(20)

            text = QLabel(tip)
            text.setWordWrap(True)
            text.setStyleSheet("""
                color: #5d4300;
                font-size: 14px;
                font-weight: 500;
                line-height: 22px;
            """)

            tip_layout.addWidget(icon)
            tip_layout.addWidget(text, 1)

            layout.addWidget(tip_widget)

        return card

    def create_footer(self):
        """Create footer with close button"""
        footer = QFrame()
        footer.setFixedHeight(80)
        footer.setStyleSheet("QFrame { background: white; border-top: 1px solid #f0f0f0; }")

        layout = QHBoxLayout(footer)
        layout.setContentsMargins(40, 20, 40, 20)

        layout.addStretch()

        close_btn = QPushButton("Got it!")
        close_btn.setCursor(Qt.PointingHandCursor)
        close_btn.setFixedSize(140, 44)
        close_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #5a9d5e, stop:1 #7fbc83);
                color: white;
                border: none;
                border-radius: 22px;
                font-size: 15px;
                font-weight: 700;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #4a8c4d, stop:1 #6eb172);
            }
            QPushButton:pressed {
                background: #3a7c3d;
            }
        """)
        close_btn.clicked.connect(self.close)

        layout.addWidget(close_btn)

        return footer   


class HomePage(QWidget):
    """Enhanced home page with modern Quick Actions and Overview"""
    
    # Navigation signals
    navigate_to_input = Signal()
    navigate_to_evaluation = Signal()
    navigate_to_reports = Signal()
    navigate_to_knowledge = Signal()

    def show_user_guide(self):
        """Show the user guide dialog"""
        guide = UserGuideDialog(self)
        guide.show()
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.stat_cards = {}
        self.init_ui()
        
    def init_ui(self):
        """Initialize user interface"""
        self.setStyleSheet("background: #faf9f5;")
        
        # Scroll area
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("QScrollArea { background: transparent; border: none; }")
        
        container = QWidget()
        container.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(container)
        layout.setContentsMargins(40, 0, 40, 40)
        layout.setSpacing(40)
        
        # Hero welcome section
        layout.addWidget(self.create_hero_section())
        
        # Statistics section
        layout.addWidget(self.create_section_header("Overview", "Track your agricultural data at a glance"))
        layout.addLayout(self.create_stats_section())
        
        # Quick actions
        layout.addSpacing(20)
        layout.addWidget(self.create_section_header("Quick Actions", "Get started with common tasks"))
        layout.addLayout(self.create_quick_actions())
        
        layout.addStretch()
        
        scroll.setWidget(container)
        
        # Main layout
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(scroll)
    
    def create_hero_section(self):
        """Create modern hero section with darkened background image and responsive text"""
        from PySide6.QtGui import QPixmap, QPainter, QPainterPath, QBrush, QColor
        from PySide6.QtCore import QRectF
        from pathlib import Path
        
        # Main container
        card = QFrame()
        card.setFixedHeight(380)
        card.setStyleSheet("""
            QFrame {
                background: #2d5a2e;
                border-radius: 20px;
                border: none;
            }
        """)
        
        shadow = QGraphicsDropShadowEffect()
        shadow.setBlurRadius(45)
        shadow.setXOffset(0)
        shadow.setYOffset(0)  # ← Changed from 12 to 0
        shadow.setColor(QColor(0, 0, 0, 25))
        card.setGraphicsEffect(shadow)

        
        # Main layout
        main_layout = QVBoxLayout(card)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)
        
        # ========== DARKENED IMAGE LABEL ==========
        class DarkenedImageLabel(QLabel):
            """Custom label that draws image with dark overlay"""
            def __init__(self, radius=32, darkness=0.55, parent=None):
                super().__init__(parent)
                self.radius = radius
                self.darkness = darkness  # 0.0 = no dark, 1.0 = fully dark
                self._pixmap = None
                
            def setPixmapDarkened(self, pixmap):
                self._pixmap = pixmap
                self.update()
                
            def paintEvent(self, event):
                if self._pixmap:
                    painter = QPainter(self)
                    painter.setRenderHint(QPainter.Antialiasing)
                    painter.setRenderHint(QPainter.SmoothPixmapTransform)
                    
                    # Create rounded rectangle clip path
                    path = QPainterPath()
                    path.addRoundedRect(QRectF(self.rect()), self.radius, self.radius)
                    painter.setClipPath(path)
                    
                    # Draw scaled pixmap
                    scaled_pixmap = self._pixmap.scaled(
                        self.size(),
                        Qt.KeepAspectRatioByExpanding,
                        Qt.SmoothTransformation
                    )
                    
                    x = (self.width() - scaled_pixmap.width()) // 2
                    y = (self.height() - scaled_pixmap.height()) // 2
                    painter.drawPixmap(x, y, scaled_pixmap)
                    
                    # Draw dark overlay on top
                    darkness_alpha = int(self.darkness * 255)
                    overlay_color = QColor(0, 0, 0, darkness_alpha)
                    painter.fillRect(self.rect(), overlay_color)
                else:
                    super().paintEvent(event)
        
        
        # Create darkened image label (60% darkness)
        bg_image = DarkenedImageLabel(radius=20, darkness=0.60, parent=card)
        bg_image.setGeometry(0, 0, card.width(), card.height())
        
        # Load image
        try:
            base_dir = Path(__file__).parent.parent.parent.parent
            image_path = base_dir / "SoilWise" / "assets" / "images" / "hero-background.jpeg"
            
            if image_path.exists():
                pixmap = QPixmap(str(image_path))
                if not pixmap.isNull():
                    bg_image.setPixmapDarkened(pixmap)
                    print(f"✅ Hero background loaded with darkening!")
                else:
                    bg_image.setStyleSheet("background: #3d6a3e; border-radius: 32px;")
                    print(f"❌ Could not load pixmap")
            else:
                bg_image.setStyleSheet("background: #3d6a3e; border-radius: 32px;")
                print(f"⚠️ Image not found")
        except Exception as e:
            bg_image.setStyleSheet("background: #3d6a3e; border-radius: 32px;")
            print(f"❌ Error: {e}")
        
        bg_image.lower()  # Send to back
        
        # ========== CONTENT LAYER ==========
        content_container = QWidget(card)
        content_layout = QHBoxLayout(content_container)
        content_layout.setContentsMargins(64, 64, 64, 64)
        content_layout.setSpacing(40)
        
        # Left content section
        left_section = QWidget()
        left_section.setStyleSheet("background: transparent;")
        left_layout = QVBoxLayout(left_section)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(20)
        left_layout.setAlignment(Qt.AlignVCenter | Qt.AlignLeft)
        
        # Title - RESPONSIVE SIZING
        title = QLabel("Welcome to SoilWise!")
        title.setStyleSheet("""
            color: #ffffff;
            font-size: 44px;
            font-weight: 900;
            letter-spacing: -1.5px;
            background: transparent;
            line-height: 1.1;
        """)
        title.setAlignment(Qt.AlignLeft)
        title.setWordWrap(True)
        
        # Text shadow for depth
        title_shadow = QGraphicsDropShadowEffect()
        title_shadow.setBlurRadius(25)
        title_shadow.setXOffset(0)
        title_shadow.setYOffset(4)
        title_shadow.setColor(QColor(0, 0, 0, 120))
        title.setGraphicsEffect(title_shadow)
        
        # Description - RESPONSIVE
        description = QLabel(
            "Intelligent crop suitability evaluation using advanced soil analysis "
            "and knowledge-based recommendations."
        )
        description.setWordWrap(True)
        description.setStyleSheet("""
            color: #ffffff;
            font-size: 16px;
            font-weight: 500;
            line-height: 28px;
            background: transparent;
        """)
        
        desc_shadow = QGraphicsDropShadowEffect()
        desc_shadow.setBlurRadius(20)
        desc_shadow.setXOffset(0)
        desc_shadow.setYOffset(3)
        desc_shadow.setColor(QColor(0, 0, 0, 110))
        description.setGraphicsEffect(desc_shadow)
        
        # Button
        action_button = QPushButton("Get Started")
        action_button.setCursor(Qt.PointingHandCursor)
        action_button.setFixedHeight(54)
        action_button.setFixedWidth(180)
        action_button.setStyleSheet("""
            QPushButton {
                background: rgba(255, 255, 255, 0.25);
                color: white;
                border: 2px solid rgba(255, 255, 255, 0.6);
                border-radius: 27px;
                font-size: 16px;
                font-weight: 700;
                padding: 14px 28px;
            }
            QPushButton:hover {
                background: rgba(255, 255, 255, 0.35);
                border: 2px solid rgba(255, 255, 255, 0.8);
            }
            QPushButton:pressed {
                background: rgba(255, 255, 255, 0.18);
            }
        """)

        action_button.clicked.connect(self.show_user_guide)

        
        button_shadow = QGraphicsDropShadowEffect()
        button_shadow.setBlurRadius(20)
        button_shadow.setXOffset(0)
        button_shadow.setYOffset(6)
        button_shadow.setColor(QColor(0, 0, 0, 90))
        action_button.setGraphicsEffect(button_shadow)
        
        left_layout.addWidget(title)
        left_layout.addSpacing(6)
        left_layout.addWidget(description)
        left_layout.addSpacing(22)
        left_layout.addWidget(action_button, 0, Qt.AlignLeft)
        left_layout.addStretch()
        
        # Right spacer
        right_spacer = QWidget()
        right_spacer.setStyleSheet("background: transparent;")
        
        content_layout.addWidget(left_section, 7)
        content_layout.addWidget(right_spacer, 3)
        
        main_layout.addWidget(content_container)
        content_container.raise_()  # Bring to front
        
        # ========== RESIZE HANDLER ==========
        def resizeEvent(event):
            # Always resize background to fill the entire card
            bg_image.setGeometry(0, 0, card.width(), card.height())
            bg_image.update()
            QFrame.resizeEvent(card, event)

        card._bg_image = bg_image
        card.resizeEvent = resizeEvent
        
        return card


    
    def create_section_header(self, title, subtitle):
        """Create section header with title and subtitle"""
        container = QWidget()
        container.setStyleSheet("background: transparent;")
        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(6)
        
        title_label = QLabel(title)
        title_label.setStyleSheet("""
            color: #1e293b;
            font-size: 28px;
            font-weight: 800;
            letter-spacing: -0.5px;
        """)
        
        subtitle_label = QLabel(subtitle)
        subtitle_label.setStyleSheet("""
            color: #64748b;
            font-size: 15px;
            font-weight: 500;
        """)
        
        layout.addWidget(title_label)
        layout.addWidget(subtitle_label)
        
        return container
    
    def create_stats_section(self):
        """Create enhanced statistics cards with modern styling"""
        grid = QGridLayout()
        grid.setSpacing(24)
        
        stats = [
            ("▥", "SOIL SAMPLES", "0", "#6b9d6e"),
            ("⚘", "CROPS EVALUATED", "0", "#5a9d5e"),
            ("◱", "REPORTS GENERATED", "0", "#7c9885"),
            ("✓", "SUITABILITY", "0%", "#4a8c4d")
        ]
        
        for i, (icon, title, value, color) in enumerate(stats):
            key = title.lower() 
            card = EnhancedStatCard(icon, title, value, color)
            self.stat_cards[key] = card
            grid.addWidget(card, 0, i)
        
        return grid
    
    def create_quick_actions(self):
        """Create enhanced action buttons with modern card-style design"""
        grid = QGridLayout()
        grid.setSpacing(24)
        grid.setHorizontalSpacing(24)
        grid.setVerticalSpacing(20)
        
        btn_input = EnhancedActionButton("Enter Soil Data", "▥", primary=True)
        btn_input.clicked.connect(self.navigate_to_input.emit)
        grid.addWidget(btn_input, 0, 0)
        
        btn_eval = EnhancedActionButton("Run Evaluation", "⚘", primary=True)
        btn_eval.clicked.connect(self.navigate_to_evaluation.emit)
        grid.addWidget(btn_eval, 0, 1)
        
        btn_reports = EnhancedActionButton("View Reports", "◱", secondary=True)
        btn_reports.clicked.connect(self.navigate_to_reports.emit)
        grid.addWidget(btn_reports, 1, 0)
        
        btn_kb = EnhancedActionButton("Evaluation History", "◐", secondary=True)
        btn_kb.clicked.connect(self.navigate_to_knowledge.emit)
        grid.addWidget(btn_kb, 1, 1)
        
        return grid
    
    def update_statistics(self, stats=None):
        """Update statistics display"""
        if stats is None:
            stats = {
                'soil_samples': 0,
                'crops_evaluated': 0,
                'evaluations': 0,
                'success_rate': 0
            }
        
        # Update each stat card (using lowercase keys with spaces)
        self.stat_cards['soil samples'].update_value(
            str(stats.get('soil_samples', 0))
        )
        self.stat_cards['crops evaluated'].update_value(
            str(stats.get('crops_evaluated', 0))
        )
        self.stat_cards['reports generated'].update_value(
            str(stats.get('evaluations', 0))
        )
        
        # Format suitability rate with % symbol
        suitability_rate = stats.get('suitability_rate', 0)
        self.stat_cards['suitability'].update_value(f"{suitability_rate}%")


    def refresh(self):
        """Refresh the home page with latest data from database"""
        try:
            # Get database manager instance
            db = DatabaseManager()
            
            # Use get_connection() context manager
            with db.get_connection() as conn:
                cursor = conn.cursor()
                
                # 1. COUNT SOIL SAMPLES (distinct input_id from evaluation_results)
                cursor.execute("""
                    SELECT COUNT(DISTINCT input_id) 
                    FROM evaluation_results 
                    WHERE input_id IS NOT NULL
                """)
                result = cursor.fetchone()
                soil_samples = result[0] if result else 0
                
                # 2. COUNT CROPS EVALUATED (distinct crop_id)
                cursor.execute("""
                    SELECT COUNT(DISTINCT crop_id) 
                    FROM evaluation_results 
                    WHERE crop_id IS NOT NULL
                """)
                result = cursor.fetchone()
                crops_evaluated = result[0] if result else 0
                
                # 3. COUNT TOTAL EVALUATIONS (reports generated)
                cursor.execute("""
                    SELECT COUNT(*) 
                    FROM evaluation_results
                """)
                result = cursor.fetchone()
                total_evaluations = result[0] if result else 0
                
                # 4. CALCULATE SUCCESS RATE (S1 and S2 classifications)
                if total_evaluations > 0:
                    cursor.execute("""
                        SELECT COUNT(*) 
                        FROM evaluation_results 
                        WHERE lsc IN ('S1', 'S2')
                    """)
                    result = cursor.fetchone()
                    successful = result[0] if result else 0
                    success_rate = int((successful / total_evaluations) * 100)
                else:
                    success_rate = 0
                
                # Update the statistics display
                stats = {
                    'soil_samples': soil_samples,
                    'crops_evaluated': crops_evaluated,
                    'evaluations': total_evaluations,
                    'suitability_rate': success_rate
                }
                
                self.update_statistics(stats)
                print(f"📊 Home page refreshed: {soil_samples} samples, "
                    f"{crops_evaluated} crops, {total_evaluations} evaluations, "
                    f"{success_rate}% success")
                
        except Exception as e:
            print(f"❌ Error refreshing home page: {e}")
            import traceback
            traceback.print_exc()
            # Show zeros on error
            self.update_statistics()




# Demo application
class DemoWindow(QMainWindow):
    """Demo window to showcase the enhanced home page"""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("SoilWise - Enhanced Home Page")
        self.setMinimumSize(1200, 800)
        
        # Set modern font
        font = QFont("Segoe UI", 10)
        QApplication.instance().setFont(font)
        
        # Create home page
        home_page = HomePage()
        
        # Connect signals to demo actions
        home_page.navigate_to_input.connect(lambda: print("Navigate to: Soil Data Input"))
        home_page.navigate_to_evaluation.connect(lambda: print("Navigate to: Crop Evaluation"))
        home_page.navigate_to_reports.connect(lambda: print("Navigate to: Reports"))
        home_page.navigate_to_knowledge.connect(lambda: print("Navigate to: Knowledge Base"))
        
        # Update with sample data
        home_page.update_statistics({
            'soil_samples': 127,
            'crops_evaluated': 43,
            'evaluations': 89,
            'success_rate': 92
        })
        
        self.setCentralWidget(home_page)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle("Fusion")
    
    window = DemoWindow()
    window.show()
    
    sys.exit(app.exec())
