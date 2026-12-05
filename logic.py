from PyQt6.QtWidgets import *
from vote_gui import *
import csv

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self) -> None:
        """
        This defines the basic values and sets up the UI.
        It sets the default vote values to 0.
        It connects the clear, submit, and results button to their respective methods.
        """
        super().__init__()
        self.setupUi(self)
        self.__white_votes = 0
        self.__jackman_votes = 0
        self.__grace_votes = 0
        self.clear_button.clicked.connect(lambda: self.clear())
        self.submit_button.clicked.connect(lambda: self.submit())
        self.results_button.clicked.connect(lambda: self.results())
    def clear(self) -> None:
        """
        This clears all fields.
        It deselects all radio buttons, clears the text field, and clears all text from the bottom of the screen.
        """
        self.vote_id_input.clear()
        self.text_options.setCurrentWidget(self.page_1)
        self.white_button.setChecked(False)
        self.jackman_button.setChecked(False)
        self.grace_button.setChecked(False)
    def submit(self) -> None:
        """
        This method gets the voter_id and adds a vote to a candidate if the input is correct.
        If the voter_id is not a digit, has already been used, or not 9 digits, it gives an error.
        If no candidate has been selected, or multiple have been selected, it gives an error message.
        If the voter_id is correct and one candidate has been selected, it saves the voter_id to a csv file and counts the vote.
        """
        voter_id = self.vote_id_input.text().strip()
        if voter_id.isdigit() == False or len(voter_id) != 9:
            self.text_options.setCurrentWidget(self.page_2)
            return
        voter_id_file = (open('voter.csv', 'r', newline=''))
        csv_reader = csv.reader(voter_id_file)
        for row in csv_reader:
            if voter_id in row:
                voter_id_file.close()
                self.text_options.setCurrentWidget(self.page_7)
                return
        voter_id_file.close()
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
            self.__white_votes = self.__white_votes + 1
        elif self.jackman_button.isChecked():
            self.__jackman_votes = self.__jackman_votes + 1
        elif self.grace_button.isChecked():
            self.__grace_votes = self.__grace_votes + 1
        else:
            self.text_options.setCurrentWidget(self.page_3)
            return
        write_voter_id = open('voter.csv', 'a', newline='')
        csv_writer = csv.writer(write_voter_id)
        csv_writer.writerow([voter_id])
        write_voter_id.close()
        self.text_options.setCurrentWidget(self.page_5)
    def results(self) -> None:
        """
        This method shows how many votes each candidate has, and shows the candidate with the most votes.
        If there is a tie, no one wins.
        """
        if self.__white_votes > self.__jackman_votes and self.__white_votes > self.__grace_votes:
            winner = 'Betty White'
        elif self.__jackman_votes > self.__white_votes and self.__jackman_votes > self.__grace_votes:
            winner = 'Hugh Jackman'
        elif self.__grace_votes > self.__white_votes and self.__grace_votes > self.__jackman_votes:
            winner = 'McKenna Grace'
        else:
            winner = 'No one'
        self.results_text.setText(
            f'RESULTS:\n'
            f'Betty White Votes: {self.__white_votes}\n'
            f'Hugh Jackman Votes: {self.__jackman_votes}\n'
            f'McKenna Grace Votes: {self.__grace_votes}\n'
            f'{winner} is the winner!'
        )
        self.text_options.setCurrentWidget(self.page_6)