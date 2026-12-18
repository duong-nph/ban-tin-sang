# 💻 Công nghệ

## 🔴 Tin quan trọng

### Cập nhật: NemesIIS làm hàng chục cơ quan liên bang Mỹ bị xâm nhập, hệ thống cảnh báo khẩn của Bộ Tư pháp bị chiếm
**Nguồn:** [Cybersecurity Dive](https://www.cybersecuritydive.com/news/cyberattacks-government-agencies-nemesiis-cisa-congress/886031/) · [Technology.org](https://www.technology.org/2026/12/17/doj-emergency-alert-system-breach-ai-hackers-nemesiis-artex/) · [Political.org](https://political.org/2026/12/16/justice-department-emergency-alert-system-breached-in-ai-powered-hacking-wave-targeting-microsoft-flaw/) — 17/12/2026

Bản tin 17/12 đã nêu lỗ hổng CVE-2026-142748 (NemesIIS) trong ASP.NET/IIS. Diễn biến mới trong hai ngày qua cho thấy tác động lên khu vực công lớn hơn dự kiến. Theo Cybersecurity Dive, kẻ tấn công xâm nhập hơn một chục cơ quan liên bang chỉ vài giờ sau khi Microsoft công bố lỗ hổng, và một nguồn tin nói ít nhất 20 cơ quan đã gặp "một mức độ sự cố nào đó". Nhiều nỗ lực khai thác nhắm vào gần như mọi cơ quan chưa vá trong vòng 12 giờ đầu.

CISA đã đưa lỗ hổng vào danh mục khai thác ngày 9/12 và yêu cầu các cơ quan dân sự liên bang vá hoặc ngắt kết nối hệ thống bị ảnh hưởng trước 12/12. Một số báo cáo cho biết hệ thống cảnh báo khẩn của Bộ Tư pháp Mỹ bị xâm nhập qua lỗ hổng này; phía Bộ Tư pháp mô tả đó là nền tảng cũ đang chuẩn bị loại bỏ và đã đưa nó ngoại tuyến. Có nguồn nói dữ liệu nhân sự có thể đã bị sao chép, nhưng thông tin này đến từ các trang tổng hợp nhỏ nên chưa xác nhận.

Số liệu còn chênh lệch. Một đơn vị theo dõi (Infrawatch) nêu hơn 80 trang web chính phủ Mỹ bị khai thác, trong khi CISA và FBI chưa công bố số máy chủ hay danh sách cơ quan bị ảnh hưởng. Một số bài cũng gắn chiến dịch với công cụ tấn công dùng AI và nêu tốc độ từ xâm nhập đến cài ransomware chỉ 57 giây; các chi tiết này lấy từ báo cáo thứ cấp, chưa kiểm chứng độc lập. Điểm số CVSS cũng được ghi khác nhau (9,8 hoặc 10,0), nhưng các nguồn thống nhất đây là lỗ hổng thực thi mã từ xa không cần xác thực.

**Vì sao quan trọng:** Đây là một trong những đợt tấn công vào cơ quan liên bang nhanh nhất ghi nhận được sau khi có bản vá. Thời gian giữa công bố lỗ hổng và khai thác đã rút xuống còn tính bằng giờ, trong khi nhiều tổ chức mất nhiều ngày mới vá xong. Khoá máy ASP.NET bị đánh cắp còn cho phép kẻ xấu quay lại sau khi đã vá.

**Theo dõi tiếp:** danh sách cơ quan bị ảnh hưởng, phản ứng của Quốc hội Mỹ, và liệu CISA/FBI công bố số liệu chính thức.

### Trung Quốc cấp phép xuất khẩu robot chân và linh kiện từ 29/12, phần mềm cũng bị kiểm soát
**Nguồn:** [Unite.AI](https://unite.ai/china-sets-export-controls-on-legged-robots-and-ai-software) · [The AI Insider](https://theaiinsider.tech/2026/12/03/china-imposes-export-controls-on-humanoid-and-other-robots-components-and-software/) · [Let's Data Science](https://letsdatascience.com/news/china-imposes-export-controls-on-legged-robots-joints-and-so-9cae45d3) — 03/12/2026

Bộ Thương mại và cơ quan hải quan Trung Quốc thông báo ngày 30/11 rằng từ 29/12 một số robot chân và robot chân-bánh tiên tiến, khớp, bàn tay khéo léo, phần mềm và công nghệ liên quan phải có giấy phép xuất khẩu. Bản tin 17/12 chỉ nhắc quy định này ở dạng bối cảnh; vì hiệu lực chỉ còn khoảng 10 ngày nên đáng nhìn kỹ hơn.

Theo các báo cáo, ngưỡng áp dụng gồm robot chân nặng từ 80 kg trở lên kể cả pin, di chuyển từ 20 km/h bằng chân, hoặc có liên lạc vô tuyến/vệ tinh. Một nguồn khác nêu khớp chuyên dụng cho robot chân có mô-men xoắn trên 200 N·m cũng cần giấy phép (hai nguồn nêu ngưỡng khác nhau, chưa đối chiếu được văn bản gốc). Chính phủ Trung Quốc cho biết robot hình người hai chân nhìn chung ít bị ảnh hưởng nếu không thể lắp ráp thành robot đạt ngưỡng nói trên.

Điều khoản về phần mềm và know-how khiến phạm vi rộng hơn phần cứng. Một phân tích cho rằng ngay cả robot hình người được miễn vẫn có thể phụ thuộc hệ điều hành, công cụ mô phỏng hoặc hệ thống huấn luyện cần giấy phép (đây là diễn giải, không phải tuyên bố chính thức). Thông báo cũng chưa nói rõ cách xử lý các đơn hàng đang thực hiện. Động thái diễn ra sau khi Mỹ đưa robot tiên tiến sản xuất ở nước ngoài vào danh sách Covered List của FCC.

**Vì sao quan trọng:** Cuộc đối đầu công nghệ Mỹ – Trung đang mở rộng từ chip sang robot, nơi Trung Quốc chiếm phần lớn lượng xuất xưởng. Các nhà sản xuất robot và nhà nhập khẩu ở châu Á, trong đó có Việt Nam, có thể phải rà soát chuỗi cung ứng.

**Theo dõi tiếp:** hướng dẫn chi tiết về cấp phép trước 29/12 và phản ứng của các hãng robot Trung Quốc.

## 🟡 Đáng chú ý
- **Lutnick ra điều trần Thượng viện về kiểm soát xuất khẩu chip Nvidia** — Techmeme dẫn tin Bộ trưởng Thương mại Howard Lutnick điều trần ngày 17/12 trước Thượng viện liên quan tới một "vụ bê bối chip Nvidia", và Nvidia yêu cầu các nhà cung cấp đám mây AI kiểm tra khách hàng của khách hàng. Chưa đọc được bài gốc nên nội dung chưa xác nhận. ([Techmeme](https://www.techmeme.com/))
- **Nvidia RTX Spark mini PC bắt đầu bán** — CNBC cho biết các máy đầu tiên từ Asus, Dell và MSI ra mắt ngày 17/12. Chưa có thông số chi tiết. ([CNBC](https://www.cnbc.com/technology/))
- **Google dàn xếp với FTC khoảng 1 tỷ USD** — Theo tiêu đề trên Techmeme/CNBC, Google đồng ý trả khoản này và cho phép trường học tắt tính năng AI. Chi tiết điều khoản chưa xác nhận. ([Techmeme](https://www.techmeme.com/))
- **TikTok bị EU phạt khoảng 2 tỷ USD** — Ars Technica qua Techmeme nêu đây là mức phạt cao nhất theo luật công nghệ của EU; chưa kiểm chứng căn cứ pháp lý và ngày công bố. ([Techmeme](https://www.techmeme.com/))

## ⚪ Điểm qua
- Báo cáo thị trường nêu lượng robot hình người xuất xưởng vượt 38.000 chiếc (số liệu từ một trang tổng hợp, chưa kiểm chứng). ([Humanoid.guide](https://humanoid.guide/category/news))
- XPeng đặt mục tiêu bắt đầu sản xuất robot Iron vào tháng 1/2027. ([Humanoid.guide](https://humanoid.guide/category/news))
- Không tìm được tin mới đáng kể về lượng tử, viễn thông hay tin công nghệ liên quan Việt Nam trong cửa sổ 24 giờ qua.
