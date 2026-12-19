# 💻 Công nghệ

## 🔴 Tin quan trọng

### Cập nhật: Microsoft xác nhận lỗ hổng IIS thứ ba trong tháng 12 bị khai thác, ngay sau chiến dịch NemesIIS
**Nguồn:** [BleepingComputer](https://www.bleepingcomputer.com/news/microsoft/microsoft-flags-windows-iis2bleed-flaw-as-actively-exploited/) · [SecurityWeek](https://www.securityweek.com/microsoft-ships-out-of-band-fix-for-another-exploited-iis-flaw/) · [CSO Online](https://csoonline.com/article/4259799/microsoft-rushes-out-of-bound-fix-for-another-iis-flaw-just-days-after-nemesiis.html) — 17/12/2026

Tháng 12 có ba lỗ hổng trên máy chủ web IIS của Microsoft bị khai thác. Thứ nhất là NemesIIS (CVE-2026-142748), lỗi nghiêm trọng được vá trong đợt Patch Tuesday 08/12, ban đầu được ghi là chưa bị khai thác nhưng sau một ngày đã bị lợi dụng rộng rãi. Thứ hai là CVE-2026-105519 (CVSS 8,1, Microsoft xếp mức Critical), vá khẩn cấp ngoài chu kỳ ngày 10/12; CISA đưa vào danh mục lỗ hổng bị khai thác với hạn xử lý liên bang 13/12, và cấu hình cần thiết thu hẹp số máy chủ có thể bị ảnh hưởng còn khoảng 72.000.

Thứ ba là IIS2Bleed (CVE-2026-145705): ngày 17/12 Microsoft cho biết có "bằng chứng đáng tin cậy" về việc khai thác từ 16/12. Hãng chưa nêu thời điểm bắt đầu tấn công hay nhóm đứng sau, và số liệu chi tiết giữa các nguồn còn khác nhau. Các báo cáo trước đó gắn NemesIIS với vụ xâm nhập hàng chục cơ quan liên bang Mỹ, trong đó có hệ thống cảnh báo khẩn của Bộ Tư pháp.

**Vì sao quan trọng:** Ba lỗ hổng cùng một thành phần trong vòng hai tuần cho thấy IIS là mục tiêu ưu tiên, và chu kỳ vá hiện nay không theo kịp tốc độ khai thác. Các tổ chức chạy IIS (kể cả ở Việt Nam) nên vá ngay và rà soát dấu hiệu bị xâm nhập.

**Theo dõi tiếp:** Thông báo của Microsoft MSRC, số liệu chính thức về cơ quan bị ảnh hưởng và việc CISA có thêm yêu cầu cho IIS2Bleed hay không.

## 🟡 Đáng chú ý
- **Bản tin an ninh mạng tuần: lỗ hổng iPhone và ví tiền mã hóa** — The Hacker News tổng hợp tuần 14/12 có zero-day IIS, phần mềm gián điệp trên iPhone, mã độc cấy vào ví tiền mã hóa và công cụ AI giả mạo. ([The Hacker News](https://thehackernews.com/2026/12/weekly-recap-exchange-0-day-iphone.html))
- **Bắt giữ ở Romania liên quan dịch vụ lưu trữ "chống đạn" cho tội phạm mạng** — Một công dân Ukraine 25 tuổi bị bắt ngày 09/12 và tòa Bucharest ra lệnh tạm giam ngày 10/12. Đây là tin ngoài cửa sổ, chỉ dùng làm bối cảnh. ([The Hacker News](https://thehackernews.com/2026/12/weekly-recap-exchange-0-day-iphone.html))

## ⚪ Điểm qua
- Không tìm thấy tin lượng tử, robot hay viễn thông mới trong cửa sổ; các chủ đề kiểm soát xuất khẩu chip Nvidia và lệnh cấp phép xuất khẩu robot của Trung Quốc từ 29/12 vẫn theo bản tin hôm trước.
