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
        voter_id_file = (open('voter_csv', 'r', newline=''))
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
            else:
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
                    self.text_options.setCurrentWidget(self.page_5)
                elif self.jackman_button.isChecked():
                    self.jackman_votes = self.jackman_votes + 1
                    self.text_options.setCurrentWidget(self.page_5)
                elif self.grace_button.isChecked():
                    self.grace_votes = self.grace_votes + 1
                    self.text_options.setCurrentWidget(self.page_5)
                else:
                    self.text_options.setCurrentWidget(self.page_3)
        voter_id_file.close()
        write_voter_id = open('voter.csv', 'a', newline='')
        csv_writer = csv.writer(write_voter_id)
        csv_writer.writerow([voter_id])
        write_voter_id.close()
        '''
        needs to get voter id. done
        needs to get candidate option. done
        save in csv file.
        not save if voter id is not digits, already in csv file, or candidate has not been chosen
        or multiple candidates chosen. 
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