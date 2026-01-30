
import sys
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QFileDialog,
    QProgressBar,
    QStatusBar
)
from PyQt6.QtCore import QThread, pyqtSignal
from PyQt6.QtGui import QFont

from load_data import load_students
from prepare_prompt import summarize_for_ai
from ai_story import generate_insight


class AnalysisWorker(QThread):
    """Background thread to prevent UI freezing during AI processing"""
    finished = pyqtSignal(str)
    error = pyqtSignal(str)
    progress = pyqtSignal(str)

    def __init__(self, csv_path=None):
        super().__init__()
        self.csv_path = csv_path

    def run(self):
        try:
            self.progress.emit("Loading CSV data...")
            if self.csv_path:
                df = load_students(self.csv_path)
            else:
                df = load_students()
            
            self.progress.emit("Preparing data summary...")
            summary = summarize_for_ai(df)
            
            self.progress.emit("Generating AI insights...")
            insight = generate_insight(summary)
            
            self.finished.emit(insight)
        except Exception as e:
            self.error.emit(str(e))


class AIDatasetApp(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("AI Dataset Insight Generator")
        self.resize(1000, 700)
        self.csv_path = None
        self.worker = None

        # Create central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout()

        # Title
        title = QLabel(" AI Dataset Insight Generator")
        title_font = QFont()
        title_font.setPointSize(16)
        title_font.setBold(True)
        title.setFont(title_font)
        layout.addWidget(title)

        # Button layout
        button_layout = QHBoxLayout()
        
        self.load_button = QPushButton(" Load CSV File")
        self.load_button.clicked.connect(self.load_csv)
        
        self.run_button = QPushButton(" Generate AI Insights")
        self.run_button.clicked.connect(self.run_analysis)
        self.run_button.setEnabled(False)  # Disabled until CSV is loaded
        
        self.clear_button = QPushButton(" Clear Output")
        self.clear_button.clicked.connect(self.clear_output)
        
        button_layout.addWidget(self.load_button)
        button_layout.addWidget(self.run_button)
        button_layout.addWidget(self.clear_button)
        layout.addLayout(button_layout)

        # File info label
        self.file_label = QLabel("No file loaded")
        self.file_label.setStyleSheet("color: gray; font-style: italic;")
        layout.addWidget(self.file_label)

        # Progress bar
        self.progress_bar = QProgressBar()
        self.progress_bar.setVisible(False)
        self.progress_bar.setRange(0, 0)  # Indeterminate progress
        layout.addWidget(self.progress_bar)

        # Output text area
        output_label = QLabel("AI Generated Insights:")
        layout.addWidget(output_label)
        
        self.output_box = QTextEdit()
        self.output_box.setReadOnly(True)
        self.output_box.setPlaceholderText("Your AI insights will appear here...")
        layout.addWidget(self.output_box)

        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready")

        central_widget.setLayout(layout)

    def load_csv(self):
        """Open file dialog to select CSV"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select CSV File",
            "",
            "CSV Files (*.csv);;All Files (*)"
        )
        
        if file_path:
            self.csv_path = file_path
            self.file_label.setText(f"📄 Loaded: {file_path}")
            self.file_label.setStyleSheet("color: green;")
            self.run_button.setEnabled(True)
            self.status_bar.showMessage(f"Loaded: {file_path}")

    def run_analysis(self):
        """Start AI analysis in background thread"""
        self.run_button.setEnabled(False)
        self.load_button.setEnabled(False)
        self.progress_bar.setVisible(True)
        self.output_box.clear()
        
        # Create and start worker thread
        self.worker = AnalysisWorker(self.csv_path)
        self.worker.finished.connect(self.on_analysis_complete)
        self.worker.error.connect(self.on_analysis_error)
        self.worker.progress.connect(self.on_progress_update)
        self.worker.start()

    def on_progress_update(self, message):
        """Update status bar with progress"""
        self.status_bar.showMessage(message)

    def on_analysis_complete(self, insight):
        """Handle successful analysis completion"""
        self.output_box.setPlainText(insight)
        self.progress_bar.setVisible(False)
        self.run_button.setEnabled(True)
        self.load_button.setEnabled(True)
        self.status_bar.showMessage("Analysis complete!")
        
        QMessageBox.information(
            self,
            "Success",
            "AI insights generated successfully!"
        )

    def on_analysis_error(self, error_msg):
        """Handle analysis errors"""
        self.progress_bar.setVisible(False)
        self.run_button.setEnabled(True)
        self.load_button.setEnabled(True)
        self.status_bar.showMessage("Error occurred")
        
        QMessageBox.critical(self, "Error", f"Analysis failed:\n{error_msg}")

    def clear_output(self):
        """Clear the output box"""
        self.output_box.clear()
        self.status_bar.showMessage("Output cleared")


def main():
    app = QApplication(sys.argv)
    
    # Optional: Set application style
    app.setStyle('Fusion')
    
    window = AIDatasetApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()