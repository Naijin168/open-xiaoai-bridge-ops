# Runbook

Replace the placeholders before running commands:

- `PVE_HOST`: Proxmox host IP or hostname.
- `LXC_ID`: LXC container ID.
- `BRIDGE_IP`: static IP used by the speaker client.
- `BRIDGE_GW`: gateway for the bridge network.
- `SPEAKER_IP`: XiaoAI speaker IP.

## Verify Bridge Status

```sh
ssh root@PVE_HOST 'pct status LXC_ID'
ssh root@PVE_HOST 'pct exec LXC_ID -- docker ps -a --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"'
ssh root@PVE_HOST 'pct exec LXC_ID -- docker logs --tail 160 open-xiaoai-bridge 2>&1'
```

Healthy signs:

- `open-xiaoai-bridge` is `Up`.
- Port `4399` is exposed.
- The bridge logs show `已启动: "0.0.0.0:4399"`.
- The XiaoZhi protocol logs show connection to `wss://api.tenclass.net/xiaozhi/v1/`.
- The AppServer logs show the speaker connected.

## Follow Real-Time Logs

```sh
ssh root@PVE_HOST 'pct exec LXC_ID -- docker logs -f open-xiaoai-bridge 2>&1'
```

Useful log markers:

- `触发唤醒: 小爱同学`
- `收到外部唤醒指令: 召唤小智`
- `before_wakeup returned: xiaozhi`
- `Wakeup session started`
- `唤醒提示`
- `小智已接管，等待用户说话`
- `检测到用户说话，开始发送音频`
- `我说`
- `小智`

## Verify Speaker Client

```sh
ssh root@SPEAKER_IP 'netstat -an | grep 4399 || true'
ssh root@SPEAKER_IP 'tail -120 /tmp/open-xiaoai-client.log 2>/dev/null | tail -90'
```

Healthy sign:

```text
ESTABLISHED ... BRIDGE_IP:4399
```

## Fix Bridge IP Drift

If the speaker keeps connecting to the old `BRIDGE_IP`, but the LXC received another DHCP address, set the LXC to static IP:

```sh
ssh root@PVE_HOST 'pct set LXC_ID -net0 name=eth0,bridge=vmbr0,ip=BRIDGE_IP/24,gw=BRIDGE_GW,type=veth'
ssh root@PVE_HOST 'pct reboot LXC_ID'
```

Then restart the speaker client:

```sh
ssh root@SPEAKER_IP 'sh /data/init.sh'
```

## Roll Back To Old Container

Keep the old container stopped but not deleted during migration:

```sh
ssh root@PVE_HOST 'pct exec LXC_ID -- docker stop open-xiaoai-bridge'
ssh root@PVE_HOST 'pct exec LXC_ID -- docker start xiaozhi-local'
```
