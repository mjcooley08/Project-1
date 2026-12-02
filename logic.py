from PyQt6.QtWidgets import *
from vote_gui import *

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        self.clear_button.clicked.connect(lambda: self.clear())
        self.submit_button.clicked.connect(lambda: self.submit())
        self.results_button.clicked.connect(lambda: self.results())
    def clear(self):
        self.vote_id_input.clear()
        self.text_options.setCurrentWidget(self.page_1)
        self.white_button.setChecked(False)
        self.jackman_button.setChecked(False)
        self.grace_button.setChecked(False)
        '''
        needs to clear all text from bottom of screen.
        needs to unselect radio button.
        '''
    def submit(self):
        pass
        '''
        needs to get voter id.
        needs to get candidate option.
        save in csv file.
        not save if voter id is not digits, already in csv file, or candidate has not been chosen.
        if successful, display vote was submitted successfully.
        if unsuccessful, display vote was not submitted successfully (id, candidate).
        '''
    def results(self):
        pass
        '''
        switch to result text.
        show votes for each candidate.
        tell user what candidate won (one with most votes).
        '''