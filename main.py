import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QLabel, QPushButton, QCheckBox, QButtonGroup,
                             QLineEdit, QRadioButton, QWidget, QVBoxLayout, QHBoxLayout, QGridLayout)
from PyQt5.QtGui import QIcon, QFont, QPixmap
from PyQt5.QtCore import Qt

#Main Window
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Professor Mule")
        self.setGeometry(700, 300, 1170, 520)
        self.setWindowIcon(QIcon("ColbyLogo.png"))

        #define attributes
        self.name_label = QLabel("Professor Mule", self)
        self.mule_image = QLabel(self)
        self.pixmap = QPixmap("ColbyMascot.jpg")
        self.info_label = QLabel("Current Courses:", self)

        #interactions for Mule 160 course
        self.course160_button = QPushButton("Mule 160", self)
        self.course160_label = QLabel("Mule 160: Series and Multi-variable Muleculus", self)
        self.objective160_label = QLabel("Learning Objective: \n"
                                         " - Sequence and Series \n"
                                         " - Vector Operations \n"
                                         " - Representing Surfaces \n"
                                         " - Partial Derivatives \n"
                                         " - Multiple Integrals \n", self)

        #for Mule 335 course
        self.course335_button = QPushButton("Mule 335", self)
        self.course335_label = QLabel("Mule 335: Mule Analysis", self)
        self.objective335_label = QLabel("Learning Objective: \n"
                                         " - Real Numbers \n"
                                         " - Sequence and Series \n"
                                         " - Introduction to Topology of R \n"
                                         " - Functional Limits and Continuity \n"
                                         " - The Derivative \n"
                                         " - Sequences and Series of Functions \n"
                                         " - Riemann Integral \n", self)

        #objects for practice problem
        self.practice_button = QPushButton("Practice", self)
        self.practice_label = QLabel("Mule Practice Problem", self)
        self.question_label = QLabel("What animal am I?", self)
        self.horse_answer = QCheckBox("A. Horse", self)
        self.donkey_answer = QCheckBox("B. Donkey", self)
        self.mule_answer = QCheckBox("C. Mule", self)
        self.number_of_answer_selected = 0
        self.correct_selected = False

        #back button
        self.home_button = QPushButton("Home", self)

        #object for form page
        self.form_label = QLabel("Submit Contact Form", self)
        self.form_button = QPushButton("Contact", self)
        self.form_question = QLabel("What class are your from?", self)
        self.radio160 = QRadioButton("Mule 160", self)
        self.radio335 = QRadioButton("Mule 335", self)
        self.form_button_group = QButtonGroup(self)
        self.submit_button = QPushButton("Submit Form", self)
        self.clicked160_num = 0
        self.clicked335_num = 0
        #name line edit widget
        self.name_line_edit = QLineEdit("What is your name?", self)

        #init user interface
        self.initUI()

    def initUI(self):

        # name_label is the name labe for professor mule
        self.name_label.setFont(QFont("Times New Roman", 40))
        self.name_label.setGeometry(0, 0, 1170, 120)
        self.name_label.setStyleSheet("color: black;"
                                 "background-color: lightblue;"
                                 "font-weight: bold;"
                                 "font-style: italic;")
        self.name_label.setAlignment(Qt.AlignVCenter)
        self.name_label.setAlignment(Qt.AlignHCenter)

        # mule_image is the image of professor mule as a label object
        self.mule_image.setGeometry(10, 130, 250, 250)

        # pixmap for mule image
        self.mule_image.setPixmap(self.pixmap)
        self.mule_image.setScaledContents(True)

        #label to list course taught
        self.info_label.setFont(QFont("Times New Roman", 25))
        self.info_label.setGeometry(10, 380, 500, 60)

        self.home_button.setGeometry(1000, 0, 170, 60)
        self.home_button.setFont(QFont("Arial", 12))
        self.home_button.clicked.connect(self.on_click_home)
        self.home_button.hide()

        self.page160()
        self.page335()
        self.page_practice()
        self.page_form()

    #setup page for course Mule 335
    def page335(self):

        #lable for Mule 160
        self.course335_label.setFont(QFont("Times New Roman", 20))
        self.course335_label.setGeometry(0, 0, 1000, 60)
        self.course335_label.setStyleSheet("color: black;"
                                      "background-color: lightblue;"
                                      "font-weight: bold;"
                                      "font-style: italic;")
        self.course335_label.setAlignment(Qt.AlignVCenter)
        self.course335_label.setAlignment(Qt.AlignHCenter)
        self.course335_label.hide()

        # button to course taught
        self.course335_button.setGeometry(200, 440, 170, 60)
        self.course335_button.setFont(QFont("Arial", 12))
        self.course335_button.clicked.connect(self.on_click335)

        #label for the objective
        self.objective335_label.setGeometry(10, 70, 500, 200)
        self.objective335_label.hide()

    # setup page for course Mule 160
    def page160(self):
        # lable for Mule 160
        self.course160_label.setFont(QFont("Times New Roman", 20))
        self.course160_label.setGeometry(0, 0, 1000, 60)
        self.course160_label.setStyleSheet("color: black;"
                                            "background-color: lightblue;"
                                            "font-weight: bold;"
                                            "font-style: italic;")
        self.course160_label.setAlignment(Qt.AlignVCenter)
        self.course160_label.setAlignment(Qt.AlignHCenter)
        self.course160_label.hide()

        # button to course taught
        self.course160_button.setGeometry(20, 440, 170, 60)
        self.course160_button.setFont(QFont("Arial", 12))
        self.course160_button.clicked.connect(self.on_click160)

        # label for the objective
        self.objective160_label.setGeometry(10, 70, 500, 150)
        self.objective160_label.hide()

    #setup pratice page
    def page_practice(self):

        # label for Practice Problem page
        self.practice_label.setFont(QFont("Times New Roman", 20))
        self.practice_label.setGeometry(0, 0, 1000, 60)
        self.practice_label.setStyleSheet("color: black;"
                                           "background-color: lightblue;"
                                           "font-weight: bold;"
                                           "font-style: italic;")
        self.practice_label.setAlignment(Qt.AlignVCenter)
        self.practice_label.setAlignment(Qt.AlignHCenter)
        self.practice_label.hide()

        #pratice button
        self.practice_button.setGeometry(380, 440, 170, 60)
        self.practice_button.setFont(QFont("Arial", 12))
        self.practice_button.clicked.connect(self.on_click_practice)

        # pratice problems label
        self.question_label.setGeometry(10, 70, 400, 40)
        self.question_label.setFont(QFont("Times New Roman", 15))
        self.question_label.hide()

        # checkbox
        self.mule_answer.setStyleSheet("font-size: 12px"
                                       "font-family: Arial")
        self.horse_answer.setStyleSheet("font-size: 12px"
                                       "font-family: Arial")
        self.donkey_answer.setStyleSheet("font-size: 12px"
                                       "font-family: Arial")

        self.mule_answer.stateChanged.connect(self.mulebox_changed)
        self.horse_answer.stateChanged.connect(self.horsebox_changed)
        self.donkey_answer.stateChanged.connect(self.horsebox_changed)

        self.horse_answer.setGeometry(30, 110, 500, 40)
        self.donkey_answer.setGeometry(30, 150, 500, 40)
        self.mule_answer.setGeometry(30, 190, 500, 40)

        self.mule_answer.hide()
        self.horse_answer.hide()
        self.donkey_answer.hide()

    #setup form page
    def page_form(self):

        # label for page form
        self.form_label.setFont(QFont("Times New Roman", 20))
        self.form_label.setGeometry(0, 0, 1000, 60)
        self.form_label.setStyleSheet("color: black;"
                                           "background-color: lightblue;"
                                           "font-weight: bold;"
                                           "font-style: italic;")
        self.form_label.setAlignment(Qt.AlignVCenter)
        self.form_label.setAlignment(Qt.AlignHCenter)
        self.form_label.hide()

        #button
        self.form_button.setGeometry(560, 440, 170, 60)
        self.form_button.setFont(QFont("Arial", 12))
        self.form_button.clicked.connect(self.on_click_form)

        #line edit
        self.name_line_edit.setGeometry(20, 70, 300, 50)
        self.name_line_edit.setStyleSheet("font-size: 20px;"
                                          "font-family: Arial")
        self.name_line_edit.hide()

        #question label
        self.form_question.setGeometry(20, 130, 400, 40)
        self.form_question.setFont(QFont("Times New Roman", 15))

        #radio buttons
        self.radio160.setGeometry(30, 170, 300, 50)
        self.radio335.setGeometry(30, 210, 390, 50)
        self.radio160.toggled.connect(self.radio160_button_changed)
        self.radio335.toggled.connect(self.radio335_button_changed)
        self.form_button_group.addButton(self.radio160)
        self.form_button_group.addButton(self.radio335)

        self.setStyleSheet("QRadioButton{" "font-size: 25px;" "font-family: Arial;" "padding: 10px" "}")

        # button to course taught
        self.submit_button.setGeometry(20, 440, 200, 60)
        self.submit_button.setFont(QFont("Arial", 12))
        self.submit_button.clicked.connect(self.on_click_submit)

        #hide widgets
        self.submit_button.hide()
        self.radio160.hide()
        self.radio335.hide()
        self.form_question.hide()

    def on_click160(self):

        self.name_label.hide()
        self.info_label.hide()
        self.mule_image.hide()
        self.course335_button.hide()
        self.course160_button.hide()
        self.course160_label.show()
        self.form_button.hide()
        self.practice_button.hide()
        self.objective160_label.show()
        self.home_button.show()

    def on_click335(self):
        self.name_label.hide()
        self.info_label.hide()
        self.mule_image.hide()
        self.course335_button.hide()
        self.course160_button.hide()
        self.course335_label.show()
        self.form_button.hide()
        self.practice_button.hide()
        self.objective335_label.show()
        self.home_button.show()

    def on_click_home(self):

        self.name_label.show()
        self.info_label.show()
        self.mule_image.show()
        self.course335_button.show()
        self.course160_button.show()
        self.course160_label.hide()
        self.objective160_label.hide()
        self.home_button.hide()
        self.practice_button.show()
        self.question_label.hide()
        self.practice_label.hide()
        self.mule_answer.hide()
        self.horse_answer.hide()
        self.donkey_answer.hide()
        self.form_label.hide()
        self.form_button.show()
        self.name_line_edit.hide()
        self.submit_button.hide()
        self.radio160.hide()
        self.radio335.hide()
        self.form_question.hide()
        self.course335_label.hide()
        self.objective335_label.hide()

    def on_click_practice(self):

        self.name_label.hide()
        self.info_label.hide()
        self.mule_image.hide()
        self.course335_button.hide()
        self.course160_button.hide()
        self.practice_button.hide()
        self.practice_label.show()
        self.question_label.show()
        self.home_button.show()
        self.mule_answer.show()
        self.horse_answer.show()
        self.donkey_answer.show()
        self.form_button.hide()

    def on_click_form(self):

        self.name_label.hide()
        self.info_label.hide()
        self.mule_image.hide()
        self.course335_button.hide()
        self.course160_button.hide()
        self.form_label.show()
        self.form_button.hide()
        self.practice_button.hide()
        self.home_button.show()
        self.name_line_edit.show()
        self.submit_button.show()
        self.radio160.show()
        self.radio335.show()
        self.form_question.show()

    def on_click_submit(self):
        if self.clicked160_num == 0 and self.clicked335_num == 0:
            print("Please Tell Me Your Class")
            return None
        text = self.name_line_edit.text()
        if text == "What is your name?":
            print("Please Enter Your Name")
            return None
        class_text = "Mule 160"
        if self.clicked335_num == 1:
            class_text = "Mule 335"
        print(f"Hello, {text} from coures {class_text}! Please contact me with the email profmule@colby.edu.")

    def mulebox_changed(self, state):
        if state == Qt.Checked:
            self.number_of_answer_selected += 1
            self.correct_selected = True
        else:
            self.number_of_answer_selected -= 1
            self.correct_selected = False
        self.check_answer()

    def donkeybox_changed(self, state):
        if state == Qt.Checked:
            self.number_of_answer_selected += 1
        else:
            self.number_of_answer_selected -= 1
        self.check_answer()

    def horsebox_changed(self, state):
        if state == Qt.Checked:
            self.number_of_answer_selected += 1
        else:
            self.number_of_answer_selected -= 1
        self.check_answer()

    def check_answer(self):
        if self.number_of_answer_selected > 1:
            print("Please Select Only One Answer")
        elif self.number_of_answer_selected < 1:
            print("Please Select An Answer")
        elif self.correct_selected:
            print("Correct!")
        else:
            print("Wrong")

    def radio160_button_changed(self):
        self.clicked160_num = 1 - self.clicked160_num

    def radio335_button_changed(self):
        self.clicked335_num = 1 - self.clicked335_num

def main():
    app = QApplication([])
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()