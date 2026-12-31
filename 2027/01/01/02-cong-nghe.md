# 💻 Công nghệ

*Lưu ý: cuối năm nguồn gốc rất thưa; nhiều mục dựa trên tin 27–31/12 và được ghi rõ ngày.*

## 🔴 Tin quan trọng

### Google xác nhận hacker đánh cắp mã nguồn hai mô hình Gemini 4, nộp hồ sơ 8-K "sự cố trọng yếu"
**Nguồn:** [CNBC](https://www.cnbc.com/2026/12/30/google-says-the-gemini-hack-was-material-it-hasnt-said-why.html) · [CyberScoop](https://cyberscoop.com/google-sec-disclosure-gemini-4-carbon-hydrogen-code-theft-breach/) · [BleepingComputer](https://www.bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach/) — 30/12/2026

Alphabet nộp Form 8-K theo điều khoản sự cố an ninh mạng trọng yếu, xác nhận kẻ tấn công đã lấy mã nguồn của hai mô hình Gemini 4 mang tên Hydrogen và Carbon. Theo các báo cáo, đây là lần đầu Google nộp loại hồ sơ này. Kẻ tấn công khai thác lỗ hổng liên quan tới thông tin đăng nhập của nhân viên để vào một môi trường thử nghiệm đám mây độc lập, vụ xâm nhập diễn ra ngày 24–25/12.

Google nói đã chặn truy cập và phối hợp với cơ quan thực thi pháp luật; công ty chưa thấy dấu hiệu mô hình bị can thiệp, nội gián hay dữ liệu khách hàng, người dùng, dữ liệu huấn luyện bị truy cập. Chưa rõ trọng số (weights) có bị lấy không: một số báo nói không, hồ sơ không nêu cụ thể, và Google chưa giải thích vì sao coi vụ việc là "trọng yếu". Cổ phiếu Alphabet giảm khoảng 1,6% ngày 29/12 trong khi CrowdStrike và Palo Alto tăng khoảng 1,5% (theo các bản tổng hợp).

**Vì sao quan trọng:** mã nguồn mô hình tiên phong là tài sản chiến lược; vụ việc đặt câu hỏi về an ninh của các phòng thí nghiệm AI và có thể kéo theo yêu cầu công bố bắt buộc với toàn ngành.

**Theo dõi tiếp:** Google có xác nhận trọng số bị lộ hay không, điều tra của cơ quan chức năng, phản ứng của SEC và các hãng AI khác.

### Reuters: Google dự kiến sản lượng TPU 2027 ngang Nvidia; Meta thuê công suất TPU
**Nguồn:** [Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/google-now-expects-build-many-145239144.html) · [NGlobe News](https://nglobenews.com/en/article/us-google-tpu-output-match-nvidia-2027-reuters-2026-12-30) · [Chip Dispatch](https://chipdispatch.com/articles/meta-leases-tpu-capacity-as-nvidia-s-grip-on-ai-compute-slips) — 29–30/12/2026

Theo Reuters dẫn nguồn ẩn danh (Google và Meta chưa xác nhận), Google dự kiến năm 2027 sản xuất số chip TPU tương đương Nvidia. Ước tính ngân hàng khác nhau do cách đếm: UBS cho Google 9 triệu chip so với Nvidia 8,8 triệu; JPMorgan 9,5 triệu so với 10,3 triệu. Bài báo lưu ý số lượng bằng nhau không có nghĩa sức mạnh tính toán bằng nhau: chip Rubin của Nvidia được nêu có hiệu năng huấn luyện gần gấp ba TPU 8t.

Meta thuê công suất chứ không mua chip. Crux AI, liên doanh của Google và Blackstone, định cho thuê khoảng 500 MW năm 2027; báo cáo ngày 02/12 nói Meta sắp ký hợp đồng 5 năm khoảng 375 MW (75% công suất), điều khoản còn đàm phán. Chưa có bằng chứng Meta giảm đơn hàng Nvidia.

**Vì sao quan trọng:** cho thấy chip tuỳ biến của Google trở thành đối thủ đáng kể đầu tiên với Nvidia về quy mô, tác động tới định giá và giá cả hạ tầng AI.

**Theo dõi tiếp:** chữ ký hợp đồng Meta–Crux, tiến độ Rubin, báo cáo quý của Nvidia.

## 🟡 Đáng chú ý
- **Trung Quốc yêu cầu giấy phép xuất khẩu robot chân, khớp và phần mềm điều khiển** — Hiệu lực 29/12; thời hạn xét 45 ngày làm việc, giấy phép thường có hiệu lực 6 tháng, gồm 10 nhóm công nghệ trong đó có hệ điều hành robot. Robot bốn chân Trung Quốc chiếm khoảng 70% doanh số toàn cầu; Unitree đang đánh giá tác động (chi tiết từ nguồn thứ cấp). ([The Next Web](https://thenextweb.com/news/china-robot-export-controls-legged-robots-joints-software), [Humanoids Daily](https://www.humanoidsdaily.com/news/china-legged-robot-export-controls-take-effect))
- **Làn sóng ransomware cuối năm** — Brunello Cucinelli báo bị đánh cắp tệp và đòi tiền chuộc (30–31/12); Fronius (Áo) kiểm soát một vụ ransomware (29/12); nhóm mới "Wasp" xuất hiện từ khoảng 24/12. ([Secure.com](https://www.secure.com/news/brunello-cucinelli-data-breach), [OT Ecosystem](https://otecosystem.com/fronius-ransomware-attack-solar-inverter/))
- **Chính sách và Big Tech** — Theo bản tin tổng hợp 30/12 (chưa kiểm chứng gốc): 5 CEO công nghệ sẽ điều trần Quốc hội ngày 09/02/2027 về rủi ro AI; Alexandr Wang của Meta xin lỗi sau khi NYT đăng phát biểu riêng tư rằng AI sẽ thay thế lao động; Apple quét liên kết iCloud công khai từ iOS 27.3. ([ByteBrief](https://bytebrief.ai/brief/2026-12-30), [AIE News](https://aienews.org/digest/2026-12-30/))

## ⚪ Điểm qua
- UBTECH hoàn thành robot hình người công nghiệp thứ 5.000 ngày 26/12, đúng một năm sau chiếc thứ 1.000. ([Humanoids Daily](https://www.humanoidsdaily.com/news/weekly-newsletter-agibot-nora-ubtech-5000-december-29))
- Atom Computing huy động 355 triệu USD vòng Series D, định giá 5,9 tỷ USD (08/12). ([Quantum Insider](https://thequantuminsider.com/2026/12/08/atom-computing-raises-355-million-series-d-5-9-billion-valuation/))
- Hughes (công ty con EchoStar) gửi chủ nợ hai phương án Chương 11 cạnh tranh (chưa xác nhận). ([Techmeme](https://www.techmeme.com/river))
