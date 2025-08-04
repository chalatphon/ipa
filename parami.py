import paramiko
import time

hostname = "192.168.138.130"
port = 22
username = "admin"
private_key_path = "D:\key\id_rsa"  # raw string


client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
devices_ip = ["192.168.138.130","172.31.69.3","172.31.69.4","172.31.69.2","172.31.69.5"]
for ip in devices_ip:
    print(f"Connecting to {ip} ...")

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

    try:
        # เชื่อมต่อด้วย private key
        client.connect(hostname=ip, username=username, key_filename=private_key_path, timeout=10)

        with client.invoke_shell() as ssh:
            print(f"Connected to {ip}")

            ssh.send("terminal length 0\n")  # ปิดหน้าจอแบ่งหน้า output
            time.sleep(1)

            ssh.send("show run\n")            # คำสั่งที่ต้องการรัน
            time.sleep(3)                     # รอให้คำสั่งประมวลผลและส่งข้อมูลกลับ

            output = ""
            while ssh.recv_ready():
                chunk = ssh.recv(4096).decode('utf-8', errors='ignore')
                output += chunk

            print(f"Output from {ip}:\n{output}")

    except Exception as e:
        print(f"Failed to connect to {ip}: {e}")

    finally:
        client.close()