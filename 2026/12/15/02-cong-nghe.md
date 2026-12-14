# 💻 Công nghệ

## 🔴 Tin quan trọng

### Sự cố Azure Storage kéo dài khoảng 11 giờ, hàng trăm chuyến bay của IndiGo bị huỷ
**Nguồn:** [ITPro](https://www.itpro.com/workplace-technology/microsoft/microsoft-outage-what-we-know-so-far-as-agent-memory-corruption-sparks-lengthy-azure-storage-disruption) · [Petri](https://petri.com/microsoft-azure-storage-outage-vms-databases/) · [Gulf Business](https://gulfbusiness.com/en/2026/tech/microsoft-says-azure-outage-broadly-mitigated-after-disruption-across-multiple-regions/) · [MLQ](https://mlq.ai/news/microsoft-azure-hit-by-global-storage-outage-after-host-agent-memory-corruption/) — 13–14/12/2026

Dịch vụ lưu trữ của Microsoft Azure gặp sự cố trên nhiều khu vực từ khoảng 17:20 UTC ngày 13/12 (một nguồn ghi 17:30). Máy ảo và cơ sở dữ liệu bị ảnh hưởng, kéo theo các dịch vụ phụ thuộc như SQL Database, Cosmos DB, Backup và Key Vault. Microsoft đánh dấu sự cố được xử lý lúc 04:30 UTC ngày 14/12, tức kéo dài khoảng 11 giờ. Đến 00:28 ngày 14/12, khoảng 97,8% nút lưu trữ bị ảnh hưởng đã được khôi phục.

Microsoft quy cho một thành phần quản lý máy chủ tên RDAgent, với dấu hiệu hỏng bộ nhớ trong tác tử này, và nói không thấy bằng chứng của một sự kiện an ninh mạng. Nguyên nhân gốc vẫn đang được điều tra; báo cáo sơ bộ sau sự cố sẽ có trong vòng 72 giờ, báo cáo cuối kèm biện pháp phòng ngừa đến sau.

Hệ quả lan sang đời thực: một số báo cáo cho biết hãng hàng không Ấn Độ IndiGo huỷ hơn 250 chuyến bay dự kiến trong ngày thứ Hai. Con số này và quy mô "nhiều châu lục" đến từ báo chí thứ cấp, chưa được đối chiếu với trang trạng thái chính thức của Azure; các nguồn cũng lệch nhau về giờ bắt đầu.

**Vì sao quan trọng:** Một lỗi ở lớp quản lý nền của lưu trữ đã làm đình trệ chuỗi dịch vụ phía trên, cho thấy mức tập trung rủi ro vào vài nhà cung cấp cloud và cách doanh nghiệp (kể cả hàng không) phụ thuộc vào chúng.

**Theo dõi tiếp:** Báo cáo sau sự cố của Microsoft (dự kiến trong 72 giờ), yêu cầu bồi thường SLA và các biện pháp chống lặp lại.

### Hai lỗ hổng IIS bị khai thác, Microsoft phát hành bản vá khẩn; Exchange cũng vào danh sách bị tấn công
**Nguồn:** [Zero Day Initiative](https://www.zerodayinitiative.com/blog/2026/12/8/the-december-2026-security-update-review) · [Rapid7](https://www.rapid7.com/blog/post/em-patch-tuesday-december-2026/) · [Senthorus](https://blog.senthorus.ch/posts/weekly_reviews/14_12_2026) · [Cybersecurity Digest](https://augustcool.substack.com/p/cybersecurity-digest-13-december) — 7–14/12/2026

Theo các bản tổng hợp an ninh mạng, lỗ hổng CVE-2026-142748 (có biệt danh NemesIIS) cho phép kẻ tấn công chiếm máy chủ web Microsoft IIS mà không cần thông tin đăng nhập. Microsoft vá ngày 8/12, nhưng các hãng bảo mật ghi nhận ít nhất 80 hệ thống chính phủ bị nhắm tới. Ngày 10/12, Microsoft tiếp tục phát hành bản vá ngoài chu kỳ cho lỗ hổng IIS thứ hai, CVE-2026-105519, cũng đang bị khai thác.

Song song, lỗ hổng giả mạo trên Exchange Server CVE-2026-145693 bị khai thác ngay khi được công bố ngày 6/12 và CISA đưa vào danh mục lỗ hổng đã bị khai thác (KEV) ngày 7/12. Các điểm đáng lo khác trong tuần gồm lỗi mức 9,1 CVSS ở máy chủ phát triển Vite (CVE-2026-140097) đang bị dùng để phát tán mã độc, và lỗi bộ lọc thư rác của Cisco Secure Email Gateway bị xác nhận đang bị khai thác.

Các số liệu này lấy từ blog và bản tin tổng hợp, tôi chưa đối chiếu được với thông báo gốc của Microsoft hay CISA, nên cần thận trọng với từng mã CVE.

**Vì sao quan trọng:** Máy chủ web và thư điện tử là hạ tầng phổ biến; khai thác không cần xác thực ở quy mô cơ quan nhà nước đòi hỏi vá ngay.

**Theo dõi tiếp:** Thêm nạn nhân được công bố, hạn vá CISA đặt cho các cơ quan liên bang.

## 🟡 Đáng chú ý
- **HashiCorp xác nhận sự cố an ninh ở HCP Terraform** — Công ty cho biết ngày 12/12 một nhóm nhỏ khách hàng bị ảnh hưởng và đã được thông báo trực tiếp; dịch vụ theo bản tổng hợp vẫn ngoại tuyến (chưa xác nhận từ nguồn gốc). ([Cybersecurity Digest](https://augustcool.substack.com/p/cybersecurity-digest-13-december))
- **Cập nhật: Nvidia, TSMC và áp lực xuất khẩu chip** — TSMC nói sẽ tuân thủ quy định mới của BIS xoá miễn trừ cho các nhà thiết kế chip Trung Quốc dùng xưởng đúc nước ngoài; các nghị sĩ Mỹ gắn đề xuất cấm xuất khẩu chip Blackwell sang Trung Quốc 18 tháng vào dự luật quốc phòng, và DOJ truy tố ba người trong vụ buôn lậu chip Nvidia. Một bản tin cho biết thượng nghị sĩ Hawley đề xuất luật mới ngày 14/12 và đàm phán AI Mỹ–Trung ở G20 Miami bị đình trệ (chưa xác nhận). ([Digitimes](https://www.digitimes.com/news/a20261214VL200/weekly-news-roundup-nvidia-samsung-tsmc-competition.html) · [Distill Intelligence](https://www.distillintelligence.com/briefings/semiconductors-ai-chips-2026-12-11))
- **Intel tiến triển ở 14A và 18A-P** — Intel báo năng suất SRAM tốt hơn dự kiến và mật độ lỗi thấp hơn ở tiến trình 14A, ký khách hàng ngoài đầu tiên cho 18A-P (chưa nêu tên), và Microsoft chọn công nghệ đóng gói EMIB của Intel cho chip tuỳ biến của Azure. ([Distill Intelligence](https://www.distillintelligence.com/briefings/semiconductors-ai-chips-2026-12-11))
- **Equatys: liên doanh vệ tinh nối thẳng điện thoại của Space42 và Viasat** — Ngày 9/12, hai bên chính thức thành lập liên doanh và trao Viasat hợp đồng 2,6 tỷ USD cho 160 vệ tinh đầu tiên (số liệu chưa đối chiếu với thông cáo gốc). ([Light Reading](https://www.lightreading.com/satellite/equatys-targets-mobile-satellite-services-by-end-2029))
- **Samsung có thể rót khoảng 226 triệu USD vào Rebellions** — Hãng khởi nghiệp chip AI Hàn Quốc, theo bản tin tổng hợp dựa trên Yonhap (chưa xác nhận). ([Longbridge](https://longbridge.com/en/news/308662860))

## ⚪ Điểm qua
- Instagram, Facebook, WhatsApp và tác tử Muse của Meta gián đoạn ngắn với hàng chục nghìn người dùng sáng 14/12 rồi hồi phục. ([Longbridge](https://longbridge.com/en/news/308662860))
- AWS và Cơ quan Phát triển Kinh tế Singapore ký biên bản ghi nhớ thêm 100 MW công suất trung tâm dữ liệu. ([Longbridge](https://longbridge.com/en/news/308662860))
- Bloomberg (qua TechCrunch) cho biết Apple dự kiến năm 2027 là năm sản phẩm lớn nhất. ([Longbridge](https://longbridge.com/en/news/308662860))
- Tháng 11, Tesla nói Optimus đã bắt đầu sản xuất ở Fremont; Figure cho biết đã tăng tốc sản xuất Figure 03 lên một robot mỗi giờ (từ tháng 4, nguồn tổng hợp). ([Robozaps](https://blog.robozaps.com/b/humanoid-robot-news-september-november-2026))
- Bản tin tháng 11: Trung Quốc thí điểm 6G tại tám tỉnh, Ericsson và Telia thử 6G ở Thụy Điển. ([TecknNexus](https://tecknexus.com/telecom-wireless-insights-november-2026/))
