# 💻 Công nghệ

## 🔴 Tin quan trọng

### Ba lỗ hổng IIS bị khai thác trong tháng 12, hàng nghìn máy chủ bị ảnh hưởng
**Cập nhật:** diễn biến tiếp nối. **Nguồn:** [BleepingComputer](https://bleepingcomputer.com/news/microsoft/microsoft-flags-windows-iis2bleed-flaw-as-actively-exploited) · [CSO Online](https://csoonline.com/article/4258791/critical-microsoft-nemesiis-flaw-exploited-broadly-hours-after-patch.html) · [CIS](https://cisecurity.org/advisory/a-vulnerability-in-microsoft-internet-information-services-iis-could-allow-for-remote-code-execution_2026-155) — 20/12/2026

Máy chủ web Microsoft IIS hứng ba đợt khai thác trong tháng. Đầu tiên là NemesIIS (CVE-2026-142748), lỗ hổng ASP.NET được vá trong Patch Tuesday 8/12: chỉ một yêu cầu HTTP được chế tạo là đủ để thực thi mã từ xa mà không cần xác thực. Huntress cho biết tính đến 12/12 ít nhất 3.346 máy chủ của 3.029 tổ chức bị ảnh hưởng.

Tiếp theo, CVE-2026-105519 (lỗi path-equivalence, CVSS 8.1) được vá khẩn ngoài chu kỳ khoảng 10–11/12 và vào danh mục lỗ hổng bị khai thác (KEV) của CISA với hạn khắc phục 13/12. Gần nhất là IIS2Bleed (CVE-2026-145705) ở HTTP.sys: Microsoft xác nhận có bằng chứng khai thác từ 16/12, CISA đặt hạn 19/12 cho các cơ quan liên bang; lỗi này có thể làm lộ machine key của ASP.NET và đã được sửa trong bản cập nhật tích lũy tháng 12. Các nguồn lệch nhau đôi chút về ngày vá, nên cần đối chiếu Security Update Guide của Microsoft.

**Vì sao quan trọng:** ba lỗ hổng cùng một nền tảng bị khai thác trong chưa đầy hai tuần cho thấy tốc độ kẻ tấn công biến bản vá thành mã khai thác (có trường hợp chỉ vài giờ). Tổ chức chạy IIS, kể cả tại Việt Nam, cần vá và rà soát máy chủ gắn internet.

**Theo dõi tiếp:** việc xoay machine key trên máy chủ đã bị lộ và báo cáo thiệt hại từ các hãng bảo mật.

## 🟡 Đáng chú ý
- **Micron giảm mạnh vì dự báo yếu** — Dự báo kết quả của Micron thấp hơn kỳ vọng khoảng 2 tỷ USD theo một báo cáo thị trường, kéo cổ phiếu xuống dù Nasdaq tăng cả tuần. ([Eurasia Business News](https://eurasiabusinessnews.com/2026/12/18/stock-market-today-december-18-2026-dow-and-sp-500-extend-gains-as-nasdaq-climbs-despite-micron-slide/))
- **Apple siết giới hạn Siri AI trong iOS 27.3 beta** — Số yêu cầu AI mỗi ngày giảm từ 320 xuống 20 (khoảng 94%). ([The Outpost](https://theoutpost.ai/archives/all/2026/12/14/))

## ⚪ Điểm qua
- Meta nói nội dung AI thực tế không gắn nhãn sẽ không được đề xuất trên Instagram (thông báo 2/12). ([The Outpost](https://theoutpost.ai/archives/all/2026/12/14/))
- Nvidia quảng bá nền tảng Rubin giảm khoảng 10 lần chi phí token suy luận (chưa xác nhận độc lập). ([Dentro](https://dentro.de/ai/news/))
