# Authorised capture replay

The included CSVs are synthetic, not PCAP output. For a hands-on lab, record only your own isolated lab traffic or use an authorised training PCAP. Open a copy in Wireshark; preserve original hash and record capture time.

Example display filters (replace documentation addresses with your authorised lab values):
- `dns`
- `ip.addr == 203.0.113.90`
- `tcp.port == 443`

Review Conversations, timestamps, TLS metadata where visible, DNS answers and connection completion. For an authorised packet capture, `zeek -r sample.pcap` creates connection/DNS logs when traffic permits; inspect relevant records. Do not infer application payload or exfiltration solely from ports or byte counts. Compare with endpoint/process and proxy data.
