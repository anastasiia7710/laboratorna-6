results = (7.45, 7.82, 7.60, 8.01, 7.93, 7.38, 8.15, 7.77, 7.89, 8.05)
print("Результати спортсмена:")
for attempt, result in enumerate(results, start=1):
    print(f"Спроба {attempt}: {result} м")
count = len(results)
print("\nКількість спроб:", count)
best = max(results)
worst = min(results)
print("Найкращий результат:", best, "м")
print("Найгірший результат:", worst, "м")
total = sum(results)
average = total / count
print("Сума результатів:", round(total, 2), "м")
print("Середнє значення:", round(average, 2), "м")
best_attempt = results.index(best) + 1
print("Номер спроби з найкращим результатом:", best_attempt)
worst_attempt = results.index(worst) + 1
print("Номер спроби з найгіршим результатом:", worst_attempt)
above_average = 0
for result in results:
    if result > average:
        above_average += 1
print("Кількість спроб вище середнього:", above_average)
print("Розкид результатів:", round(best - worst, 2), "м")
print("\n--- Підсумок ---")
print(f"Найкращий результат {best} м показано у спробі №{best_attempt}.")
print(f"Найгірший результат {worst} м показано у спробі №{worst_attempt}.")
print(f"Середній результат: {average:.2f} м.")
