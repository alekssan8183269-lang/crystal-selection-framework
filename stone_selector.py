# Код «Модуля Чувств» для Робота. Добавьте этот физический блок в ваш проект. Он использует базовые тригонометрические функции и матрицы для симуляции волновых колебаний 
# (вибрации) внутри алмазно-рубинового гибрида:

import numpy as np


class CrystalSensorySystem:
    def __init__(self):
        pass

    def test_shock_and_signal(self, crystal_density, center_integrity, frequency_khz):
        """
        Симуляция удара и проводимости сигнала.
        frequency_khz: частота входящей вибрации (низкие частоты < 100 кГц, высокие > 500 кГц)
        """
        # 1. Датчик "КОЛКОСТИ" (Хрупкости)
        # Если целостность центра падает, кристалл начинает "колоться" (генерировать внутренний шум)
        colkost_factor = (1.0 - center_integrity) * 100.0
        
        # 2. ПРОХОЖДЕНИЕ СИГНАЛА (Вибрации)
        # Алмазная оболочка (высокая плотность) отлично гонит высокие частоты
        # Изломанный красный центр гасит высокие частоты, но может резонировать на низких
        if frequency_khz < 100:  # Низкие частоты
            # Низкие частоты хорошо проходят сквозь вязкий центр
            signal_transmission = crystal_density * 95.0 * (center_integrity + 0.2)
            damping = 100.0 - signal_transmission
        else:  # Высокие частоты
            # Высокие частоты сильно рассеиваются на изломах центра, если он поврежден
            signal_transmission = crystal_density * 80.0 * center_integrity
            damping = 100.0 - signal_transmission

        # Гарантируем рамки от 0 до 100%
        signal_transmission = min(100.0, max(0.0, signal_transmission))
        damping = min(100.0, max(0.0, damping))
        
        # Робот делает вывод о состоянии
        if colkost_factor > 60.0:
            sensor_feeling = "💥 КРИТИЧЕСКАЯ КОЛКОСТЬ! Кристалл трещит по швам от удара."
        elif damping > 70.0:
            sensor_feeling = "🤫 ТИШИНА: Кристалл сработал как глушитель, полностью поглотив вибрацию."
        else:
            sensor_feeling = "📡 РЕЗОНАНС: Сигнал успешно пролетел сквозь структуру."

        return {
            "colkost": colkost_factor,                # Уровень колкости
            "transmission": signal_transmission,      # Проводимость сигнала
            "damping": damping,                        # Поглощение удара (ватты демпфирования)
            "feeling": sensor_feeling
        }



# Внедряем «Чувства» в общую Арену РоботаТеперь перепишем основной цикл управления. 
# Робот возьмёт поверхностные данные, прогонит тест на низких и высоких частотах и выдаст вам 
# детальный отчёт:

class SmartStoneCommander:
    def __init__(self):
        self.sensors = CrystalSensorySystem()
        # Исходное состояние нашего алмазно-рубинового гибрида
        self.density = 0.85          # Высокая за счет алмаза
        self.center_integrity = 0.9  # Изначально центр целый

    def run_comprehensive_test(self, iteration):
        print(f"\n================ STEP {iteration} ================")
        print("🤖 [РОБОТ-СЕЛЕКЦИОНЕР]: Запускаю поверхностное сканирование гибрида...")
        
        # Симулируем старение или нагрузку на кристалл с каждой итерацией
        self.center_integrity -= 0.05  # Центр постепенно "изнашивается" и ломается
        
        # ТЕСТ №1: Проверяем прохождение НИЗКИХ частоТ (Басы / Тяжелый удар)
        low_freq_report = self.sensors.test_shock_and_signal(self.density, self.center_integrity, frequency_khz=50)
        
        # ТЕСТ №2: Проверяем прохождение ВЫСОКИХ частот (Ультразвук / Мелкая вибрация)
        high_freq_report = self.sensors.test_shock_and_signal(self.density, self.center_integrity, frequency_khz=600)
        
        # Вывод «чувств» компьютера на экран
        print(f"\n🧠 ДАТЧИКИ ОЩУЩЕНИЙ:")
        print(f"  • Уровень колкости структуры: {low_freq_report['colkost']:.1f}%")
        print(f"  • [Низкие частоты 50 кГц]: {low_freq_report['feeling']}")
        print(f"    └─ Проводимость: {low_freq_report['transmission']:.1f}% | Поглощение удара: {low_freq_report['damping']:.1f}%")
        
        print(f"  • [Высокие частоты 600 кГц]: {high_freq_report['feeling']}")
        print(f"    └─ Проводимость: {high_freq_report['transmission']:.1f}% | Поглощение удара: {high_freq_report['damping']:.1f}%")

        # Робот анализирует данные и принимает глобальное решение
        print("\n📢 ДОКЛАД ХОЗЯИНУ:")
        if low_freq_report['damping'] > 50.0 and high_freq_report['transmission'] > 40.0:
            print('"Хозяин, мы нащупали ЗОЛОТУЮ ЖИЛУ! Нелинейный эффект подтвержден:')
            print(' Кристалл одновременно гасит сильный удар (низкие частоты) и проводит полезный сигнал (высокие)!')
            print(' Развиваем эту ветку мутации дальше!"')
        elif low_freq_report['colkost'] > 50.0:
            print('"Хозяин, хреново держит удар. Колкость зашкаливает. Центр слишком разрушен.')
            print(' Срочно меняем вектор в сторону уплотнения внешнего алмазного щита!"')
        else:
            print('"Данные собираются штатно. Эффект средний, ищу оптимальный баланс частот..."')


if __name__ == "__main__":
    commander = SmartStoneCommander()
    # Прогоняем 5 шагов поверхностного сбора данных, чтобы увидеть динамику в эволюции
    for i in range(1, 6):
        commander.run_comprehensive_test(i)