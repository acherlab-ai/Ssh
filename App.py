import subprocess

commands = [
    "apt update",
    "apt install -y openssh-server",
    "systemctl enable ssh",
    "systemctl start ssh",
    "useradd -m -s /bin/bash sshuser || true",
    "echo 'sshuser:12345678' | chpasswd",
    "sed -i 's/^#Port 22/Port 2222/' /etc/ssh/sshd_config",
    "sed -i 's/^Port 22/Port 2222/' /etc/ssh/sshd_config",
    "systemctl restart ssh"
]

for cmd in commands:
    print(f"==> {cmd}")
    subprocess.run(cmd, shell=True, check=False)

print("Hoàn tất!")
print("Đăng nhập:")
print("ssh -p 2222 sshuser@IP_VPS")
