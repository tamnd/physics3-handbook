---
title: Ghi chú
source: content/B2-energy-and-environmental-physics/03-the-greenhouse-effect/notes.md
source_hash: "4477319b"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Một ống khí.** Trong một bài giảng ở Hội Hoàng gia năm 1861, John Tyndall kể về một ống được bịt hai đầu bằng các tấm muối mỏ. Ông cho nhiệt của một khối lập phương đựng nước nóng đi qua ống, và đọc lượng nhiệt đi qua được trên một pin nhiệt điện [@tyndall1861, pp. 3-4]. Không khí khô, ôxi, nitơ và hiđrô không làm số đọc thay đổi chút nào mà ông có thể thấy được. Các khí chỉ gồm một nguyên tố chặn lại "ít hơn nhiều đến mức không thể so sánh" với các khí gồm nhiều nguyên tố [@tyndall1861, p. 34]. Ông thấy rằng hơi nước và axit cacbonic giữ lại nhiệt của mặt đất, dù chúng chỉ là những phần nhỏ của không khí. Ôxi và nitơ gần như không làm vậy [@tyndall1861, p. 28].

**Một bản ghi trên núi lửa.** Bản ghi hằng tháng về cacbon điôxit ở Mauna Loa bắt đầu từ tháng 3 năm 1958. Các giá trị đến tháng 4 năm 1974 là của C. David Keeling thuộc Viện Hải dương học Scripps, còn các giá trị sau đó là của NOAA [@noaagml2026]. Năm 1976, Keeling và các đồng nghiệp mô tả bản ghi từ năm 1958, với mức tăng từ năm này sang năm khác và chu kì theo mùa của nó [@keeling1976]. Khi Mauna Loa phun trào vào cuối tháng 11 năm 2022, việc đo được chuyển trong bảy tháng sang Maunakea, cách khoảng $\qty{34}{km}$ về phía bắc [@noaagml2026].
:::

## Nguồn và tài liệu đọc thêm

- **Mô hình lớp và các dải.** Pierrehumbert trình bày lớp xám, các dải hấp thụ của các chất khí và phổ đi ra từ một hành tinh [@pierrehumbert2010]. Sách bàn về Trái Đất và các hành tinh khác. Bài báo ngắn của ông kể cùng câu chuyện ấy trong sáu trang [@pierrehumbert2011].
- **Các mode của phân tử.** Tổng quan của Herzberg cho các mode chuẩn của từng dạng phân tử và số sóng đo được của chúng [@herzberg1945]. Cơ sở dữ liệu NIST liệt kê các dao động cơ bản đo được của cacbon điôxit, nước, mêtan và ôzôn [@cccbdb2022].
- **Đường cong Keeling.** Phòng thí nghiệm Giám sát Toàn cầu của NOAA đăng các giá trị trung bình tháng và năm ở Mauna Loa trên trang mạng của mình [@noaagml2026]. Trang này có ghi chú về phương pháp đo. Bộ dữ liệu data/B2/keeling-curve của sách này chứa cả hai loại giá trị.
- **Phổ nhìn từ vũ trụ.** Các bản ghi của CrIS được công bố mở trong kho lưu trữ của NOAA [@han2012cris]. Bộ dữ liệu data/B2/olr-spectrum giữ phổ duy nhất của @fig:ghg-cris, kèm chương trình chọn ra nó.
- **Ánh nắng ở mặt đất.** Bảng chuẩn ASTM G173 cho phổ ánh nắng phía trên khí quyển và ở mặt đất [@astm2003]. B1 dùng bảng này để giải thích màu của bầu trời.

## Giới hạn của mô hình

- **Một lớp xám.** Không khí thật gần như đen trong các dải của các chất khí và gần như trong suốt trong cửa sổ. Một giá trị $\varepsilon$ duy nhất không thể mô tả cả hai. Giá trị 0,763 được chọn để cho ra $\qty{288}{K}$; nó không phải là số đo.
- **Các lớp mỏng.** Mỗi lớp của mô hình chỉ có một nhiệt độ. Không khí thật lạnh dần đều theo độ cao, và đối lưu mang nhiệt từ mặt đất lên cao. Phần tiếp theo của chương dùng sự giảm nhiệt độ này.
- **Không có mây.** Mây gửi ánh nắng trở lại vũ trụ và cũng hấp thụ hồng ngoại. Mô hình chỉ tính đến mây qua suất phản chiếu của Chương 2.
- **Các thông lượng ở bề mặt.** Các thông lượng ở mặt đất trong Mục 1 lấy từ một mô hình khí quyển, được nạp số liệu đo về mây và hơi nước. Một trong số đó là $\qty{346.4}{W/m^2}$ đi xuống. Chúng được gắn với các thông lượng đo được ở đỉnh khí quyển, nhưng không được đo ở mặt đất [@kato2018].
- **Một phổ.** @fig:ghg-cris là một trường nhìn trên một vùng biển nhiệt đới ấm vào giữa trưa. Trên đất liền lạnh hay trên một đám mây, cửa sổ lạnh hơn và các dải cũng khác. Phổ này chỉ trải từ $\qty{650}{cm^-1}$ đến $\qty{2550}{cm^-1}$, nên nó bỏ sót dải mà phân tử nước tạo ra khi quay.
- **Chùm tia.** @eq:ghg-beam đúng cho ánh sáng có một bước sóng. Mỗi dải của một chất khí gồm nhiều vạch, mỗi vạch có một $\kappa$ riêng. Giá trị của $\kappa$ cũng thay đổi theo áp suất và nhiệt độ của chất khí.
- **Bảng ánh nắng.** Phổ ở mặt đất trong @fig:ghg-sunlight-air được tính cho một bầu trời quang đãng chuẩn, không đo vào một ngày cụ thể [@astm2003].

## Ứng dụng ngày nay

- **Dự báo thời tiết.** Các trung tâm dự báo đưa phổ của CrIS và của các thiết bị tương tự vào mô hình của họ. Nhiệt độ trong mỗi dải cho họ biết nhiệt độ và lượng hơi nước ở từng độ cao.
- **Cảm biến khí.** Một cảm biến cacbon điôxit rẻ tiền trong lớp học chiếu hồng ngoại ở $\qty{4.26}{µm}$ qua một buồng không khí nhỏ. Nó đo xem mode co giãn phản đối xứng lấy đi bao nhiêu.
- **Nhiệt kế hồng ngoại.** Một nhiệt kế hồng ngoại nhìn qua cửa sổ từ $\qty{8}{µm}$ đến $\qty{14}{µm}$. Qua cửa sổ ấy, nó thấy bề mặt mà nó chĩa vào, không thấy lớp không khí ở giữa.
- **Hành tinh của các ngôi sao khác.** Các kính thiên văn trong vũ trụ đọc phổ khí quyển của các hành tinh quanh những ngôi sao khác. Chúng tìm các dải của nước, cacbon điôxit và mêtan (A1).

## Thảo luận

1. Một người bạn nói rằng nitơ chiếm 78 phần trăm không khí, nên nó phải gây ra phần lớn sự nóng lên. Hãy dùng @fig:ghg-modes để trả lời.
2. Hãy thảo luận vì sao mô hình lớp giữ lượng hồng ngoại rời hành tinh ở $\qty{241}{W/m^2}$, nhưng vẫn làm bề mặt ấm lên.
3. Không khí gửi xuống mặt đất nhiều hồng ngoại hơn lượng ánh nắng mà Mặt Trời gửi tới. Hãy thảo luận xem điều này có vi phạm định luật bảo toàn năng lượng hay không.
4. Hãy thảo luận vì sao nhiệt độ sáng trong dải của cacbon điôxit ở @fig:ghg-cris lạnh hơn mọi phần của mặt biển bên dưới.
5. Một nhà kính bằng kính và khí quyển của một hành tinh đều giữ ấm một bề mặt. Hãy thảo luận xem chúng khác nhau thế nào.
6. Hãy dùng cửa sổ từ $\qty{8}{µm}$ đến $\qty{13}{µm}$ để thảo luận vì sao một đêm sa mạc quang đãng lạnh hơn một đêm nhiều mây.

Chỉ cho một người bạn: hãy đặt bàn tay cách một nồi nước nóng màu sẫm vài xentimét, rồi đặt một tấm kính vào giữa. Hãy giải thích vì sao bàn tay thấy bớt ấm, dù bạn vẫn nhìn thấy cái nồi.

## Đi tiếp đến đâu

Mô hình lớp và các dải giải thích $\qty{33}{K}$ của Chương 2. Phần tiếp theo của chương hỏi vì sao thêm một phân tử cacbon điôxit vẫn có tác dụng khi tâm dải của nó đã đen. Thêm khí sẽ nâng độ cao mà từ đó dải này thoát ra vũ trụ lên vùng không khí lạnh hơn, và Trái Đất phát ra ít hơn. Từ đó ta có cưỡng bức của việc tăng gấp đôi lượng khí và hàm lôgarit của câu hỏi Dự đoán. Điều đó cũng biến độ dốc $\lambda_\mathrm{c}$ của Chương 2 thành phản ứng Planck. Hơi nước làm độ dốc thật nhỏ hơn $\qty{3.78}{W/(m^2 K)}$, và thời gian hồi phục dài hơn. Chương 6 dùng phổ ánh nắng ở mặt đất cho pin mặt trời. Chương 13 biến cưỡng bức của cacbon điôxit thành các kịch bản cho tương lai.
