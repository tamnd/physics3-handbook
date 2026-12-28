---
title: Cân bằng năng lượng của Trái Đất
source: content/B2-energy-and-environmental-physics/02-the-earths-energy-balance/index.md
source_hash: "9aab962b"
translator: agent
reviewed_by: ""
---

::: figure fig:ebl-opening {fig=b2-02-opening width=1}
Các dòng ánh nắng và hồng ngoại trung bình của Trái Đất, tính bằng $\mathrm{W/m^2}$, lấy trung bình trên toàn cầu và trong các năm 2001 đến 2022, theo CERES [@loeb2018; @kato2018]. Bề rộng của mỗi dải tỉ lệ với thông lượng của nó. Ở đỉnh khí quyển, $\qty{340.5}{W/m^2}$ ánh nắng đi vào, $\qty{99.0}{W/m^2}$ trở lại vũ trụ, và $\qty{240.5}{W/m^2}$ hồng ngoại đi ra. Ở mặt đất, hồng ngoại đi lên, $\qty{398.8}{W/m^2}$, lớn hơn lượng ánh nắng tới mặt đất.
:::

Khi Mặt Trời ở thiên đỉnh, nó chiếu tới mỗi mét vuông ở đỉnh khí quyển $\qty{1361}{W}$. Lấy trung bình trên cả Trái Đất và cả năm, con số này gần bằng một phần tư, $\qty{340.5}{W/m^2}$, và @fig:ebl-opening cho thấy năng lượng ấy đi đâu. Gần một phần ba trở lại ngay vũ trụ. Phần còn lại làm ấm mặt đất, biển và không khí. Trái Đất phát trở ra một công suất gần bằng thế dưới dạng hồng ngoại, $\qty{240.5}{W/m^2}$.

Những con số này đặt ra một câu hỏi. Nếu Trái Đất là một quả cầu nhận ánh nắng rồi trả hết lại dưới dạng hồng ngoại thì nó ấm đến mức nào. Câu trả lời, khoảng $\qty{255}{K}$, lạnh hơn nhiều so với mặt đất nơi chúng ta sống. Hình đã cho một gợi ý đầu tiên: mặt đất phát lên nhiều hồng ngoại hơn lượng ánh nắng nó nhận, vì khí quyển gửi hồng ngoại trở xuống mặt đất.

Chương này xây dựng cân bằng năng lượng của một hành tinh từng bước một. Trước hết là ánh nắng tới Trái Đất, cách một hành tinh hình cầu chia nó ra, và cách nó đổi theo vĩ độ và theo mùa. Sau đó ta đo phần bị gửi trở lại, tức suất phản chiếu, bằng số liệu của CERES. Tiếp theo ta cân ánh nắng được hấp thụ với hồng ngoại phát ra và tìm nhiệt độ phát xạ. Mặt Trăng, với ngày nóng và đêm lạnh, giúp kiểm tra kết quả bằng số đo thật. Sao Thuỷ, Sao Kim và Sao Hoả kiểm tra nó thêm lần nữa, và cho thấy khí quyển của một hành tinh thêm vào những gì. Cuối cùng ta gán cho Trái Đất một nhiệt dung, đọc xem ngày nay nó lệch khỏi cân bằng bao xa, và đo ánh nắng ở mặt đất bằng một lon sơn đen.

## Mục tiêu

Sau chương này bạn có thể:

- tìm tổng độ rọi Mặt Trời từ công suất của Mặt Trời, và nói nó đổi bao nhiêu qua chu kì Mặt Trời và theo quỹ đạo;
- giải thích thừa số 4 giữa tổng độ rọi Mặt Trời và bức xạ mặt trời tới trung bình, và tính bức xạ mặt trời tới theo ngày ở mọi vĩ độ và mọi ngày;
- định nghĩa suất phản chiếu, đọc suất phản chiếu của các bề mặt và của cả Trái Đất từ số liệu CERES, và tìm lượng ánh nắng Trái Đất hấp thụ;
- viết cân bằng năng lượng của một hành tinh và tính nhiệt độ phát xạ của nó, $\qty{255}{K}$ đối với Trái Đất;
- tìm sự thay đổi của nhiệt độ phát xạ theo tổng độ rọi Mặt Trời và theo suất phản chiếu;
- giải thích vì sao một vật có ngày nóng, đêm lạnh có nhiệt độ trung bình thấp hơn căn bậc bốn của trung bình $T^4$, và kiểm tra ý đó bằng số liệu Diviner của Mặt Trăng;
- đọc từ số liệu CERES cách khí quyển và đại dương mang năng lượng từ vùng nhiệt đới về hai cực;
- so sánh nhiệt độ phát xạ và nhiệt độ bề mặt của Sao Thuỷ, Sao Kim, Trái Đất và Sao Hoả, và chỉ ra $\qty{33}{K}$ mà khí quyển của Trái Đất thêm vào;
- viết phương trình của một hành tinh có nhiệt dung, tìm thời gian hồi phục của nó, và đọc mức mất cân bằng hiện nay vào khoảng $\qty{1}{W/m^2}$;
- đo ánh nắng trực tiếp bằng một lon nước sơn đen, và ngoại suy nó tới một đường đi không có không khí.

## Bạn đã sẵn sàng chưa?

Chương này dùng định luật Stefan-Boltzmann của T1 và quy luật nghịch đảo bình phương của thông lượng trong A1. Bạn hãy thử trả lời các câu hỏi. Nếu sai câu nào, bạn đọc lại phần được ghi sau câu đó.

::: check chk:ebl-ready
1. Tìm công suất mà $\qty{1}{m^2}$ của một vật đen ở $\qty{300}{K}$ phát ra. Lấy $\sigma = \qty{5.670e-8}{W/(m^2 K^4)}$. (T1, @eq:htr-stefan)
2. Một vật đen phát ra $\qty{1000}{W/m^2}$. Tìm nhiệt độ của nó. (T1, @eq:htr-stefan)
3. Một bóng đèn phát $\qty{60}{W}$ ánh sáng theo mọi hướng. Tìm thông lượng ở $\qty{2.0}{m}$ và ở $\qty{4.0}{m}$. (A1, @eq:tel-inverse-square)
4. Tìm tỉ số giữa diện tích mặt cầu bán kính $R$ và diện tích hình tròn lớn nhất của nó.
:::

## Dự đoán

Giả sử Trái Đất không có khí quyển nhưng vẫn nhận ánh nắng và phát hồng ngoại như bây giờ. Trước khi đọc tiếp, bạn hãy ghi ra dự đoán về nhiệt độ trung bình của nó: trên hay dưới $\qty{0}{°C}$, và chênh khoảng bao nhiêu. Sau đó đoán xem trong một năm xích đạo hay Bắc Cực nhận nhiều ánh nắng hơn, và gấp bao nhiêu lần. @sec:ebl-balance trả lời câu hỏi thứ nhất, còn @sec:ebl-sunlight trả lời câu thứ hai.
