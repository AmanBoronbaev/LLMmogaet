# C-002 · more-itertools/time_limited: после тайм-аута повторный next() снова читает источник

**policy_hold, не подавать.** 4 115 звёзд на 29 декабря 2026. Поведение воспроизведено на CPython 3.12.16 и [публичном релизе 11.2.1](https://github.com/more-itertools/more-itertools/releases/tag/v11.2.1), SHA 4aeb4338ae1407d8da9723e86da99efeb446f719. Сверена реализация на [master a49d0c5](https://github.com/more-itertools/more-itertools/blob/a49d0c5db3087f8788b0c0c9cf11769e1240850d/more_itertools/more.py#L3646-L3693); отдельно с master не запускалось.

```python
from time import sleep
from more_itertools import time_limited
src = map(int, ("10", "N/A", "20"))
it = time_limited(.01, src)
sleep(.04)
print(next(it, "STOP"), it.timed_out)  # STOP True: anticipated, one item inspected
print(next(it, "STOP"))                # ValueError from converting the next source item
```

[Протокол итераторов Python](https://docs.python.org/3/library/stdtypes.html#iterator-types) требует, чтобы после первого StopIteration последующие вызовы продолжали давать StopIteration. Ошибка не в том, что **первый** просроченный элемент уже взят — такое поведение документировано. Ошибка в том, что **следующий** вызов идёт в источник после установленного timed_out. Контроль: при нулевом лимите два вызова вернули STOP, источник остался цел. Для обычного списка ("10","20","30") при положительном просроченном лимите два STOP израсходовали два элемента. Публичное наблюдение #487 касается запроса флага состояния, не повторного next(): https://github.com/more-itertools/more-itertools/issues/487 . [Поиск issues](https://github.com/search?q=repo%3Amore-itertools%2Fmore-itertools+time_limited&type=issues) и [PR](https://github.com/search?q=repo%3Amore-itertools%2Fmore-itertools+time_limited&type=pullrequests), все статусы.

Причина остановки — [правила](https://github.com/more-itertools/more-itertools/blob/a49d0c5db3087f8788b0c0c9cf11769e1240850d/AGENTS.md#L11-L18) требуют для обнаруженных при помощи ИИ проблем затронутый пример **из промышленного использования**, допустима его анонимизация. У нас только синтетическое воспроизведение. Не выдавать его за production, не просить мейнтейнеров проверять гипотетическое применение. Не возобновлять без реального разрешённого к раскрытию пользовательского сценария.
