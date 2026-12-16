# 💻 Công nghệ

## 🔴 Tin quan trọng

### Mỹ siết kiểm soát xuất khẩu công nghệ lượng tử và chip, có hiệu lực từ 15/12; Trung Quốc dọa đáp trả
**Nguồn:** [The Quantum Insider](https://thequantuminsider.com/2026/12/14/u-s-restricts-exports-of-critical-quantum-computing-technologies/) · [KPMG](https://kpmg.com/us/en/taxnewsflash/news/2026/12/bis-quantum-semiconductor-export-controls.html) · [Investing.com](https://www.investing.com/news/economy-news/china-vows-to-protect-interests-over-new-us-quantum-chip-export-curbs-5085352) — 14/12/2026

Cục Công nghiệp và An ninh (BIS) thuộc Bộ Thương mại Mỹ ban hành quy tắc tạm thời cuối cùng "Implementation of Certain Controls on Critical Quantum and Semiconductor Technologies", có hiệu lực 15/12. Quy tắc yêu cầu giấy phép xuất khẩu toàn cầu cho bốn nhóm hàng: hệ thống làm lạnh heli quy mô lớn (từ 1.500 W ở 4,5 K), phần mềm thiết kế chip cryogenic, hốc cộng hưởng siêu ổn định, và công nghệ/phần mềm cấp điện mặt sau (BSPD) cho chip. Thời gian góp ý là 60 ngày. Các nhà cung cấp khí công nghiệp như Linde và Air Liquide nằm trong số bị ảnh hưởng.

Bộ Thương mại Trung Quốc cho biết ngày 14/12 sẽ đánh giá tác động và có "biện pháp cần thiết" để bảo vệ lợi ích. Trước đó, ngày 10/12, Bắc Kinh cũng phản đối các điều khoản chip và AI trong dự luật NDAA năm tài khóa 2027.

**Vì sao quan trọng:** Đây là mở rộng kiểm soát xuất khẩu sang chuỗi cung ứng của máy tính lượng tử và công nghệ chip thế hệ mới, đúng lúc đình chiến thương mại Mỹ – Trung sắp hết hạn (10/01/2027). Rủi ro trả đũa (như khoáng sản hiếm) có thể ảnh hưởng ngành bán dẫn toàn cầu.

**Theo dõi tiếp:** phản ứng chính thức của Trung Quốc và góp ý trong 60 ngày.

### Sâu NemesIIS khai thác lỗ hổng nghiêm trọng ASP.NET/IIS, ESET phát hiện biến thể tự lây lan
**Nguồn:** [The Hacker News](https://thehackernews.com/2026/12/critical-aspnet-nemesiis-flaw-under.html) · [ESET](https://eset.com/blog/en/business-topics/threat-landscape/nemesiis-vulnerability-microsoft-net-framework/) · [Huntress](https://huntress.com/blog/nemesiis-exploitation-iis-aspnet) — 14/12/2026

Lỗ hổng CVE-2026-142748 (CVSS 9,8), dạng chèn mã trong ASP.NET của .NET Framework, ảnh hưởng Windows Server 2012 tới 2025 (ASP.NET Core không bị). Microsoft vá ngày 8/12, CISA đưa vào danh mục lỗ hổng bị khai thác (KEV) ngày 9/12, và ESET công bố ngày 14/12 một biến thể sâu tự lây lan tên Autohunt.

Huntress ghi nhận 2.261 máy chủ thuộc khoảng 1.437 tổ chức bị ảnh hưởng tính đến 10/12; một tổng hợp khác nêu ít nhất 3.395 máy chủ (hai con số từ hai bộ theo dõi khác nhau). Kẻ tấn công cài ransomware (Mallox, Weaxor, Sorry) và thu thập khóa máy ASP.NET, nên chỉ vá là chưa đủ nếu máy chủ đã bị chiếm quyền.

**Vì sao quan trọng:** Máy chủ IIS phổ biến trong doanh nghiệp và cơ quan nhà nước; khoá máy bị đánh cắp cho phép kẻ tấn công quay lại sau khi vá.

**Theo dõi tiếp:** quản trị viên cần vá ngay, xoay vòng khoá máy ASP.NET và rà soát dấu hiệu xâm nhập.

## 🟡 Đáng chú ý
- **SpaceX phát triển chip AI cùng Broadcom, sản xuất tại TSMC** — Theo Reuters qua Techmeme (16/12), sớm nhất giữa 2028, thiết kế có thể chưa xong tới 2029; chưa kiểm chứng vai trò Broadcom. ([Techmeme](https://www.techmeme.com/261216/p66))
- **Giá DRAM/HBM tiếp tục tăng** — TrendForce: Samsung tăng giá DRAM quý 4 khoảng 20% so với quý trước; nguồn cung chặt có thể kéo dài đến 2028. ([TrendForce](https://trendforce.com/news/2026/12/08/news-samsung-reportedly-raises-4q-dram-prices-by-around-20-qoq-with-hbm-and-server-dram-leading-gains))
- **Apple hoãn vô thời hạn tính năng AI nghe trên Apple Watch** — Siri Recap và Live Rewind lẽ ra có trong watchOS 27.3 nhưng bị hoãn do lo ngại quyền riêng tư và hiệu quả. ([Business Standard](https://business-standard.com/amp/technology/tech-news/apple-delays-watch-ai-listening-features-indefinitely-amid-privacy-concerns-126121500160_1.html))
- **Sự cố Microsoft 365** — Teams, SharePoint, OneDrive gián đoạn ngày 14–15/12 (incident MO1591835); một nguồn nêu nguyên nhân ở Azure Front Door khu vực Tây Âu. ([Thurrott](https://www.thurrott.com/cloud/344862/microsoft-is-investing-issue-preventing-users-from-accessing-microsoft-365-services))
- **Nvidia công bố loạt dự án lượng tử** — Tập trung giảm lỗi và số qubit; trước đó Quantinuum chạy tính toán chịu lỗi trên chip Helios 98 qubit có GPU Nvidia hỗ trợ. ([IT Brief](https://itbrief.com.au/story/nvidia-unveils-quantum-projects-to-cut-errors-qubits))

## ⚪ Điểm qua
- Pudu sẽ mang robot hình người D9 và D7 tới CES 2027. ([Robotics & Automation News](https://roboticsandautomationnews.com/2026/12/16/pudu-robotics-ces-2027-humanoid-d7-tomo-s/108776/))
- Bối cảnh: Trung Quốc kiểm soát xuất khẩu robot hình người từ 01/12. ([TimesLIVE](https://www.timeslive.co.za/news/world/2026-12-03-china-unveils-humanoid-military-robot/))
- Không tìm được tin viễn thông đáng kể trong 24 giờ qua.
