import matplotlib.pyplot as plt

days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
scores = [70, 85, 60, 90, 75]

plt.plot(days, scores)
plt.show()

plt.plot(days, scores)
plt.title('My Quiz Score Tracker')
plt.xlabel('Days Of The Week')
plt.ylabel('Scores')
plt.grid(True)
plt.ylim(0, 100)
plt.show()

plt.plot(days, scores, color='blue', marker='o', linestyle='dashed', linewidth=2)
plt.title('My Quiz Score Tracker')
plt.xlabel('Days Of The Week')
plt.ylabel('Scores')
plt.grid(True)
plt.ylim(0, 100)
plt.show()

plt.bar(days, scores,  color='red')
plt.title('My Quiz Score Bar Chart')
plt.xlabel('Days Of The Week')
plt.ylabel('Scores')
plt.ylim(0, 100)
plt.show()