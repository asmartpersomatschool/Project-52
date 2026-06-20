#In this assignment, you will build a My Smart Switch Bit Monitor program using Python. The program treats each bit as a smart home switch and helps students inspect which switches are ON or OFF using binary values, set bits, bit masks, and bitwise checks.
class SmartSwitchMonitor:
    def __init__(self):
        self.switches = 0

    def display_status(self):
        print(f"\nCurrent System State:")
        print(f"Binary:  {self.switches:08b}")
        print(f"Decimal: {self.switches}")
        print("-" * 25)

    def is_switch_on(self, position):
        mask = 1 << position
        return (self.switches & mask) != 0

    def turn_on(self, position):
        mask = 1 << position
        self.switches |= mask
        print(f"Switch {position} turned ON.")

    def turn_off(self, position):
        mask = ~(1 << position)
        self.switches &= mask
        print(f"Switch {position} turned OFF.")
    
    def toggle(self, position):
        mask = 1 << position
        self.switches ^= mask
        print(f"Switch {position} state toggled.")

if __name__ == "__main__":
    monitor = SmartSwitchMonitor()

    monitor.turn_on(2)
    monitor.turn_on(5)
    monitor.turn_on(7)
    monitor.display_status()

    print(f"Is Switch 2 ON? {monitor.is_switch_on(2)}")
    print(f"Is Switch 3 ON? {monitor.is_switch_on(3)}")

    monitor.toggle(5)
    monitor.display_status()

    monitor.turn_off(7)
    monitor.display_status()