from PySide6.QtCharts import (QChart, QBarSeries, QBarSet, QBarCategoryAxis, QValueAxis)
from PySide6.QtCore import Qt
from analysis import categories_sum


def monthly_sum_chart(month):

    # Create a bar chart of expenses per category for a given month.

    series = QBarSeries()
    cat_sum = categories_sum(month)
    set0 = QBarSet("Expenses")

    categories = []
    for cat, value in cat_sum.items():
        categories.append(cat)
        set0.append(value)

    series.append(set0)

    chart = QChart()
    chart.addSeries(series)
    # chart.setTitle('chart')
    chart.setAnimationOptions(QChart.AnimationOption.SeriesAnimations)

    axis_x = QBarCategoryAxis()
    axis_x.append(categories)
    axis_x.setLabelsAngle(-45)
    chart.addAxis(axis_x, Qt.AlignmentFlag.AlignBottom)
    series.attachAxis(axis_x)

    axis_y = QValueAxis()
    chart.addAxis(axis_y, Qt.AlignmentFlag.AlignLeft)
    series.attachAxis(axis_y)

    return chart
