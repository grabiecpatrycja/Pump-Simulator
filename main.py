import time
from datetime import datetime
from device import Pump
from logger import init_db, log_to_db
from mqtt_publisher import connect, disconnect, send

def main() -> None:
    init_db()

    pump = Pump()
    pump.start()
    connect()

    try:
        while True:
            pump.run()
            status = pump.get_status()
            timestamp = datetime.now().isoformat(timespec='seconds')
            
            status['timestamp'] = timestamp

            log_to_db(status)
            send(status)
            time.sleep(10)
    except KeyboardInterrupt:
        print('Simulation completed.')
        disconnect()

if __name__ == "__main__":
    main()