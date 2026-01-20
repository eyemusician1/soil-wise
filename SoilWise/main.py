"""
SoilWise/main.py
Application entry point - Optimized for fast startup
"""

import sys
from PySide6.QtWidgets import QApplication


def main():
    """Main application entry point with lazy imports for faster startup"""
    
    # Create application FIRST (lightweight, no heavy imports yet)
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    
    # Set basic app properties early
    app.setApplicationName("SoilWise")
    app.setOrganizationName("CICS")
    
    # ✅ LAZY IMPORTS: Import heavy modules AFTER app is created
    # This defers loading logger, constants, and MainWindow until needed
    from SoilWise.utils.logger import setup_logger
    from SoilWise.config.constants import APP_NAME, APP_VERSION
    from SoilWise.ui.main_window import MainWindow
    
    # Setup logger (now that we need it)
    logger = setup_logger(__name__, 'soilwise.log')
    
    logger.info("=" * 60)
    logger.info(f"Starting {APP_NAME} v{APP_VERSION}")
    logger.info("=" * 60)
    
    try:
        logger.info("QApplication created")
        
        # Create and show main window
        window = MainWindow()
        window.show()
        logger.info("Main window displayed")
        
        # Start event loop
        logger.info("Starting event loop")
        exit_code = app.exec()
        
        logger.info(f"Application exited with code: {exit_code}")
        return exit_code
        
    except Exception as e:
        logger.critical(f"Application crashed: {str(e)}", exc_info=True)
        return 1


if __name__ == "__main__":
    sys.exit(main())