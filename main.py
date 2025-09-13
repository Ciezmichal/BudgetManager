import pandas as pd
import datetime as dt
from PySide6.QtCore import Qt
from PySide6.QtCharts import QChartView
from dateutil.relativedelta import relativedelta
from constants import CATEGORY_LIST
from analysis import daily_sum
from charts import monthly_sum_chart
from data_manager import load_data, save_data
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QGridLayout,
                               QCalendarWidget, QVBoxLayout, QLineEdit, QLabel,
                               QComboBox, QPushButton, QTableWidget, QTableWidgetItem, QTabWidget, QSizePolicy)



class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Budget manager")

        self.df = load_data()

        tabs = QTabWidget()
        tabs.setMovable(True)
        tabs.currentChanged.connect(self.adjust_window_size)

        # Main tab setup

        main_tab_layout = QGridLayout()

        self.calendar = QCalendarWidget()
        self.calendar.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        self.calendar.selectionChanged.connect(self.update_table)
        main_tab_layout.addWidget(self.calendar,0,0)

        form_layout = QVBoxLayout()

        self.amount_input = QLineEdit()
        self.amount_input.setPlaceholderText("Amount")

        self.category_list = QComboBox()
        self.category_list.addItems(CATEGORY_LIST)
        self.category_list.setEditable(True)

        self.description_input = QLineEdit()
        self.description_input.setPlaceholderText("Description")

        self.add_button = QPushButton("Add expense")
        self.add_button.clicked.connect(self.add_expense)

        form_layout.addWidget(QLabel("Amount:"))
        form_layout.addWidget(self.amount_input)
        form_layout.addWidget(QLabel("Category:"))
        form_layout.addWidget(self.category_list)
        form_layout.addWidget(QLabel("Description:"))
        form_layout.addWidget(self.description_input)
        form_layout.addWidget(self.add_button)

        form_container = QWidget()
        form_container.setLayout(form_layout)
        form_container.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        main_tab_layout.addWidget(form_container,0,1)

        self.table = QTableWidget()
        self.table.setMinimumSize(350, 250)
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Amount", "Category", "Description"])
        self.table.horizontalHeader().setStretchLastSection(True)
        main_tab_layout.addWidget(self.table, 0, 2)

        self.daily_sum_label = QLabel(f"Daily total:")
        main_tab_layout.addWidget(self.daily_sum_label, 1, 2)

        tab1_widget = QWidget()
        tab1_widget.setLayout(main_tab_layout)
        tabs.addTab(tab1_widget, "main")

        # Second tab setup

        tab2_widget = QWidget()

        summary_tab_layout = QGridLayout(tab2_widget)

        self.next_month_button = QPushButton("next month")
        self.next_month_button.clicked.connect(self.next_month)
        self.previous_month_button = QPushButton("previous month")
        self.previous_month_button.clicked.connect(self.previous_month)
        self.current_month_label = QLabel("current month")
        self.current_month_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        summary_tab_layout.addWidget(self.next_month_button, 0, 2)
        summary_tab_layout.addWidget(self.current_month_label, 0, 1)
        summary_tab_layout.addWidget(self.previous_month_button, 0, 0)

        self.current_month = dt.date.today().replace(day=1)
        self.chart_view = QChartView()
        summary_tab_layout.addWidget(self.chart_view, 1, 0, 1, 9)

        self.update_chart()
        tabs.addTab(tab2_widget, "expenses by category")

        self.setCentralWidget(tabs)

        self.update_table()


    def add_expense(self):

        # Add a new expense entry.

        date = self.calendar.selectedDate().toString("yyyy-MM-dd")

        new_row = {
            "date": pd.to_datetime(date),
            "amount": self.amount_input.text(),
            "category": self.category_list.currentText(),
            "description": self.description_input.text(),
        }

        self.df = pd.concat([self.df, pd.DataFrame([new_row])], ignore_index=True)
        self.amount_input.clear()
        self.description_input.clear()
        self.update_table()
        save_data(self.df)


    def update_table(self):

        # Update the daily expense table and daily sum label

        selected_date = self.calendar.selectedDate().toString("yyyy-MM-dd")
        date = pd.to_datetime(selected_date)
        filtered_data = self.df.loc[self.df["date"] == date].reset_index(drop=True)

        self.table.setRowCount(len(filtered_data))

        for row_idx, row in filtered_data.iterrows():
            self.table.setItem(row_idx, 0, QTableWidgetItem(str(row["amount"])))
            self.table.setItem(row_idx, 1, QTableWidgetItem(str(row["category"])))
            self.table.setItem(row_idx, 2, QTableWidgetItem(str(row["description"])))

        self.daily_sum_label.setText(f"Daily total: {daily_sum(selected_date)}")


    def update_chart(self):

        # Update the monthly summary chart for the currently selected month.

        chart = monthly_sum_chart(self.current_month)
        self.chart_view.setChart(chart)
        self.current_month_label.setText(self.current_month.strftime("%B %Y"))


    def next_month(self):

        # Navigate to the next month chart.

        self.current_month += relativedelta(months=1)
        self.update_chart()


    def previous_month(self):

        # Navigate to the previous month chart.

        self.current_month -= relativedelta(months=1)
        self.update_chart()


    def adjust_window_size(self, index):

        # Adjust window size depending on the selected tab.

        if index == 0:
            self.resize(900,300)
        elif index == 1:
            self.resize(1200,500)


app = QApplication()
window = MainWindow()
window.show()
app.exec()
