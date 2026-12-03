from PyQt6.QtWidgets import *
from vote_gui import *
import csv

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.white_votes = 0
        self.jackman_votes = 0
        self.grace_votes = 0
        self.clear_button.clicked.connect(lambda: self.clear())
        self.submit_button.clicked.connect(lambda: self.submit())
        self.results_button.clicked.connect(lambda: self.results())
    def clear(self):
        self.vote_id_input.clear()
        self.text_options.setCurrentWidget(self.page_1)
        self.white_button.setChecked(False)
        self.jackman_button.setChecked(False)
        self.grace_button.setChecked(False)
    def submit(self):
        voter_id = self.vote_id_input.text().strip()
        voter_id_file = (open('voter.csv', 'r', newline=''))
        csv_reader = csv.reader(voter_id_file)
        if voter_id.isdigit() == False:
            voter_id_file.close()
            self.text_options.setCurrentWidget(self.page_2)
            return
        for row in csv_reader:
            if voter_id in row:
                voter_id_file.close()
                self.text_options.setCurrentWidget(self.page_2)
                return
            if self.grace_button.isChecked() and self.jackman_button.isChecked():
                self.text_options.setCurrentWidget(self.page_4)
                self.grace_button.setChecked(False)
                self.jackman_button.setChecked(False)
                self.white_button.setChecked(False)
                voter_id_file.close()
                return
            elif self.grace_button.isChecked() and self.white_button.isChecked():
                self.text_options.setCurrentWidget(self.page_4)
                self.grace_button.setChecked(False)
                self.white_button.setChecked(False)
                voter_id_file.close()
                return
            elif self.white_button.isChecked() and self.jackman_button.isChecked():
                self.text_options.setCurrentWidget(self.page_4)
                self.jackman_button.setChecked(False)
                self.white_button.setChecked(False)
                voter_id_file.close()
                return
            if self.white_button.isChecked():
                self.white_votes = self.white_votes + 1
            elif self.jackman_button.isChecked():
                self.jackman_votes = self.jackman_votes + 1
            elif self.grace_button.isChecked():
                self.grace_votes = self.grace_votes + 1
            else:
                self.text_options.setCurrentWidget(self.page_3)
                return
        voter_id_file.close()
        write_voter_id = open('voter.csv', 'a', newline='')
        csv_writer = csv.writer(write_voter_id)
        csv_writer.writerow([voter_id])
        write_voter_id.close()
        self.text_options.setCurrentWidget(self.page_5)
    def results(self):
        if self.white_votes > self.jackman_votes and self.white_votes > self.grace_votes:
            winner = 'Betty White'
        elif self.jackman_votes > self.white_votes and self.jackman_votes > self.grace_votes:
            winner = 'Hugh Jackman'
        elif self.grace_votes > self.white_votes and self.grace_votes > self.jackman_votes:
            winner = 'McKenna Grace'
        else:
            winner = 'No one'
        self.results_text.setText(
            f'RESULTS:\n'
            f'Betty White Votes: {self.white_votes}\n'
            f'Hugh Jackman Votes: {self.jackman_votes}\n'
            f'McKenna Grace Votes: {self.grace_votes}\n'
            f'{winner} is the winner!'
        )
        self.text_options.setCurrentWidget(self.page_6)
        '''
        show votes for each candidate.
        tell user what candidate won (one with most votes).
        should say no one won if there is a tie. 
        '''