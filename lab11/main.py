import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")
charts.mkdir(exist_ok=True)

days = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]
visitors = [42, 55, 61, 58, 76, 33, 18]

plt.plot(days, visitors)

plt.title('Посещения библиотеки за неделю')
plt.xlabel('День недели')
plt.ylabel('Посетители, чел.')
plt.grid()
plt.show()

courses = ["Python", "Английский", "Дизайн", "Робототехника"]
students = [34, 21, 17, 28]

ax = plt.subplot()

bars = ax.bar(courses, students)

ax.bar_label(bars)
ax.set_title("Запись на факультативы")
ax.set_xlabel("Факультатив")
ax.set_ylabel("Студенты, чел.")
ax.set_ylim(0, 40)
plt.show()

travel_minutes = np.array([
    8, 10, 12, 12, 14, 15, 15, 16, 17, 18,
    18, 19, 20, 20, 21, 22, 23, 24, 25, 26,
    28, 30, 32, 35, 37, 40, 42, 45, 48, 52,
])


plt.hist(travel_minutes, bins = 6, edgecolor = "black")
plt.title("Время на дорогу до университета")
plt.xlabel("Время, мин.")
plt.ylabel("Число студентов")
plt.grid(axis = "y")
plt.show()

study_hours = [1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6]
test_score = [42, 47, 51, 56, 58, 64, 67, 71, 74, 81]

plt.scatter(study_hours, test_score, s=70, alpha=0.7)
plt.title("Подготовка и результат теста")
plt.xlabel("Подготовка, часы")
plt.ylabel("Баллы")
plt.show()

"""
fig, axes = plt.subplots(1, 2, figsize=(12, 4))


axl = axes[0]
axl.plot(days, visitors)
axl.set_title("Посещения библиотеки за неделю")
axl.set_xlabel("День недели")
axl.set_ylabel("Посетители, чел.")
axl.grid(True)

axr = axes[1]
bars = axr.bar(courses, students)
axr.bar_label(bars)
axr.set_title("Запись на факультативы")
axr.set_xlabel("Факультатив")
axr.set_ylabel("Студенты, чел.")
axr.set_ylim(0, 40)

fig.suptitle("Данные студенческого кампуса")
fig.tight_layout

plt.show()
"""


