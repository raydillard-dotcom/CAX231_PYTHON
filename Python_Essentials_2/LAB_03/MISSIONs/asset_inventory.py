
class Server:
    def __init__(self, hostname: str, ip_address: str, is_online: bool = True, cpu_load: float = 0.0):
        octets = ip_address.split(".")
        if len(octets) != 4 or not all(part.isdigit() and 0 <= int(part) <= 255 for part in octets):
            raise ValueError(f"Invalid IPv4 address: '{ip_address}'")

        self.hostname = hostname
        self.ip_address = ip_address
        self.is_online = bool(is_online)
        self.cpu_load = cpu_load

    @property
    def cpu_load(self) -> float:
        return self._cpu_load

    @cpu_load.setter
    def cpu_load(self, value: float) -> None:
        if not (0.0 <= value <= 100.0):
            raise ValueError(f"CPU load must be between 0.0 and 100.0, got {value}")
        self._cpu_load = float(value)

    def reboot(self) -> None:
        print(f"Rebooting {self.hostname}...")
        self.is_online = True
        self.cpu_load = 0.0

    def get_summary(self) -> str:
        status = "ONLINE" if self.is_online else "OFFLINE"
        return f"[{status}] {self.hostname} ({self.ip_address}) - CPU: {self._cpu_load:.1f}%"

    def __str__(self) -> str:
        return self.get_summary()

class PhysicalServer(Server):
    def __init__(
        self,
        hostname: str,
        ip_address: str,
        rack_location: str,
        is_online: bool = True,
        cpu_load: float = 0.0,
    ):
        super().__init__(hostname, ip_address, is_online=is_online, cpu_load=cpu_load)
        self.rack_location = rack_location

    def get_summary(self) -> str:
        return f"{super().get_summary()} | Location: {self.rack_location}"

class VirtualMachine(Server):
    def __init__(
        self,
        hostname: str,
        ip_address: str,
        hypervisor: str,
        is_online: bool = True,
        cpu_load: float = 0.0,
    ):
        super().__init__(hostname, ip_address, is_online=is_online, cpu_load=cpu_load)
        self.hypervisor = hypervisor

    def get_summary(self) -> str:
        return f"{super().get_summary()} | Host: {self.hypervisor}"

class DataCenter:
    def __init__(self, name: str):
        self.name = name
        self.servers: list[Server] = []

    def add_server(self, server: Server) -> None:
        self.servers.append(server)

    def print_inventory(self) -> None:
        print(f"=== Inventory for {self.name} ===")
        for server in self.servers:
            print(server.get_summary())

    def get_high_cpu_servers(self, threshold: float = 80.0) -> list[Server]:
        return [server for server in self.servers if server.cpu_load > threshold]

if __name__ == "__main__":
    dc = DataCenter("DC-East-Core")

    web_01 = Server("web-01", "10.0.1.15", is_online=True, cpu_load=22.5)
    db_01 = PhysicalServer("db-01", "10.0.1.10", rack_location="Rack-B4", is_online=True, cpu_load=88.0)
    app_01 = VirtualMachine("app-01", "10.0.2.20", hypervisor="esxi-host-02", is_online=True, cpu_load=91.5)
    batch_01 = VirtualMachine("batch-01", "10.0.2.25", hypervisor="esxi-host-01", is_online=False, cpu_load=0.0)

    for node in (web_01, db_01, app_01, batch_01):
        dc.add_server(node)

    dc.print_inventory()

    print("\n--- High CPU Alert (> 80.0%) ---")
    alerts = dc.get_high_cpu_servers(threshold=80.0)
    for host in alerts:
        print(host)

    print("\n--- Remediation & Reboot ---")
    for host in alerts:
        host.reboot()
        print("Post-reboot status:", host)

    print("\n--- Guardrail Checks ---")
    for bad_ip, label in [("10.0.1", "bad IP"), ("10.0.1.999", "out-of-range octet")]:
        try:
            Server("bad-host", bad_ip)
        except ValueError as err:
            print(f"Caught {label}: {err}")

    try:
        web_01.cpu_load = 145.0
    except ValueError as err:
        print(f"Caught CPU setter error: {err}")