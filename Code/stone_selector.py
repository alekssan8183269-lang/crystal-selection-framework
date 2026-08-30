import random
import sys
import time

# =====================================================================
#  БЛОК ИНСТРУМЕНТОВ (Сюда мы вживляем куски кода из сильных репозиториев)
# =====================================================================

def tool_smooth_secant(crystal_matrix):
    """Инструмент 'Топор' — Метод гладкой секущей для уплотнения решётки."""
    # Симулируем работу сильного алгоритма: уплотняем структуру
    for i in range(len(crystal_matrix)):
        crystal_matrix[i] += random.uniform(0.05, 0.15)
    
    # Симулируем затраты ресурсов (имитация вычислений)
    time.sleep(0.02) 
    return crystal_matrix, "Метод гладкой секущей (Уплотнение)"

def tool_noise_generator(crystal_matrix):
    """Инструмент 'Вилка' — Генератор шума для мутации атомов."""
    # Вносим случайные флуктуации (как роса на траве)
    for i in range(len(crystal_matrix)):
        if random.random() > 0.7:
            crystal_matrix[i] += random.uniform(-0.2, 0.2)
    
    time.sleep(0.01)
    return crystal_matrix, "Генератор шума Перлина/Стохастика"

def tool_bad_repository_fake(crystal_matrix):
    """Инструмент 'Фуфло' — Пример слабого репозитория из интернета."""
    # Жрёт много времени (ватов), а толку ноль
    time.sleep(0.2) 
    return crystal_matrix, "Слабый алгоритм-пустышка"


# =====================================================================
#  ГЛАВНЫЙ КОРПУС РОБОТА-ГЕНЕРАЛА
# =====================================================================

class StoneSelectionCommander:
    def __init__(self):
        self.tools = {}
        self.crystal_density = 0.5  # Стартовая плотность кристалла (50%)
        self.crystal_stability = 0.5  # Стартовая стабильность (50%)
        self.crystal_structure = [random.uniform(0.1, 0.9) for _ in range(10)] # Матрица атомов
        
    def plug_in_tool(self, name, func):
        """Метод для подключения новых инструментов из GitHub."""
        self.tools[name] = func
        print(f"🔌 [Робот]: Инструмент '{name}' успешно вжит в систему.")

    def run_selection_cycle(self, tool_name, target_direction):
        """Запуск одного раунда гладиаторского отбора."""
        if tool_name not in self.tools:
            print(f"❌ Ошибка: Инструмент {tool_name} не подключен!")
            return

        print(f"\n🤖 [РОБОТ-СЕЛЕКЦИОНЕР]: Анализирую текущую итерацию в сторону [{target_direction}]...")
        
        # Замеряем время выполнения (наши условные Ватты)
        start_time = time.time()
        
        # Робот применяет инструмент к кристаллу
        updated_structure, tool_description = self.tools[tool_name](self.crystal_structure)
        
        end_time = time.time()
        watts_spent = (end_time - start_time) * 1000 # Симуляция энергопотребления
        
        # Обновляем показатели камня на основе работы инструмента
        self.crystal_structure = updated_structure
        self.crystal_density = min(1.0, max(0.0, sum(self.crystal_structure) / len(self.crystal_structure)))
        self.crystal_stability += random.uniform(-0.1, 0.1)
        self.crystal_stability = min(1.0, max(0.0, self.crystal_stability))

        # Вывод «приборной панели»
        print(f"🛠️ Использован инструмент: {tool_description}")
        
        # Жёсткий фильтр ватт (Электрошок для фуфло-кода)
        if watts_spent > 50.0:
            print(f"💥 ШОК! Инструмент '{tool_name}' сожрал {watts_spent:.1f} Ватт! Код получает разряд тока.")
            self.crystal_stability *= 0.5 # Штрафуем стабильность системы из-за перегрева
            print("⚠️ Стабильность кристалла нарушена из-за перегрева процессора!")
        else:
            print(f"📉 Энергоэффективность в норме. Потрачено: {watts_spent:.1f} Ватт.")

        # Выводим графические проценты прогресса
        density_bars = int(self.crystal_density * 10)
        stability_bars = int(self.crystal_stability * 10)
        
        print("\n📊 СТАТИСТИКА ПО КРИСТАЛЛУ:")
        print(f"  • Плотность структуры:   {self.crystal_density*100:.1f}% [{'|'*density_bars}{'-'*(10-density_bars)}]")
        print(f"  • Стабильность решётки:  {self.crystal_stability*100:.1f}% [{'|'*stability_bars}{'-'*(10-stability_bars)}]")
        
        # Робот выдаёт прогноз и просит ресурсы у хозяина
        print("\n📢 ДОКЛАД ХОЗЯИНУ:")
        if self.crystal_density < 0.8:
            print(f"\"Хозяин, плотности маловато. Нужно запустить 5 000 000 итераций в сторону [Уплотнения],")
            print(f" используя '{tool_name}', чтобы посмотреть, какой синтетический Кристалл выйдет на пике.\"")
        else:
            print(f"\"Хозяин, структура идеальна! Кристалл готов к финальной селекции.\"")


# =====================================================================
#  ЗАПУСК АРЕНЫ
# =====================================================================
if __name__ == "__main__":
    # Создаем нашего Робота-Генерала
    commander = StoneSelectionCommander()
    
    # Загружаем в него инструменты (и сильные, и для теста)
    commander.plug_in_tool("топор_секущая", tool_smooth_secant)
    commander.plug_in_tool("вилка_шум", tool_noise_generator)
    commander.plug_in_tool("интернет_фуфло", tool_bad_repository_fake)
    
    # ТЕСТ 1: Пробуем сильный метод (Гладкая секущая)
    commander.run_selection_cycle("топор_секущая", "Уплотнение")
    
    # ТЕСТ 2: Пробуем запустить слабое из интернета (должен сработать электрошок)
    commander.run_selection_cycle("интернет_фуфло", "Стабилизация")
