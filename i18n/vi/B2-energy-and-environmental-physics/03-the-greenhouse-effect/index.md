---
title: Hiệu ứng nhà kính
source: content/B2-energy-and-environmental-physics/03-the-greenhouse-effect/index.md
source_hash: "38393614"
translator: agent
reviewed_by: ""
---

::: figure fig:ghg-opening {fig=b2-03-opening width=1}
Đường cong Keeling: lượng cacbon điôxit trong không khí khô ở Mauna Loa, Hawaii, theo từng tháng từ tháng 3 năm 1958 đến tháng 12 năm 2025, tính bằng µmol/mol [@noaagml2026; @keeling1976]. Sau khi núi Mauna Loa phun trào, các giá trị từ tháng 12 năm 2022 đến đầu tháng 7 năm 2023 được đo ở Maunakea, cách khoảng $\qty{34}{km}$ về phía bắc. Đường mảnh là trung bình tháng, lên xuống mỗi năm. Đường đậm là cùng bản ghi ấy sau khi đã bỏ đi chu kì trung bình của các mùa. Hình nhỏ cho thấy chu kì đó trong các năm 2015 đến 2024: không khí chứa nhiều cacbon điôxit nhất vào tháng 5 và ít nhất vào tháng 9.
:::

Tháng 3 năm 1958, Charles David Keeling của Viện Hải dương học Scripps bắt đầu đo cacbon điôxit trên Mauna Loa, một núi lửa ở Hawaii. Trạm đo nằm ở độ cao $\qty{3400}{m}$ so với mặt biển, xa các thành phố và các khu rừng [@noaagml2026]. @fig:ghg-opening cho thấy những gì bản ghi đã tìm được từ đó đến nay. Trung bình tháng đầu tiên là $\qty{315.71}{µmol/mol}$, còn trung bình của năm 2025 là $\qty{427.35}{µmol/mol}$, tức khoảng bốn phân tử trong mỗi mười nghìn phân tử [@noaagml2026].

Đường cong đi lên theo hai kiểu. Mỗi năm nó dao động khoảng $\qty{7}{µmol/mol}$. Cây cối ở bán cầu bắc lấy cacbon điôxit vào mùa hè của chúng và trả lại vào mùa đông. Vì phần lớn đất liền nằm ở bán cầu bắc, cả đường cong đi theo nhịp của chúng. Bên dưới dao động ấy, đường cong leo lên, và bây giờ nó leo nhanh hơn lúc đầu. Trong những năm 1960, trung bình năm tăng $\qty{0.86}{µmol/mol}$ mỗi năm, còn từ 2015 đến 2025 là $\qty{2.63}{µmol/mol}$ mỗi năm.

Bốn phân tử trong mười nghìn có vẻ quá ít để đáng kể. Thế nhưng Chương 2 đã thấy rằng bề mặt Trái Đất, ở $\qty{288}{K}$, ấm hơn nhiệt độ phát xạ $\qty{255}{K}$ của nó tới $\qty{33}{K}$. Chương đó cũng thấy rằng điều quan trọng không phải là toàn bộ không khí, mà là vài chất khí trong đó hấp thụ hồng ngoại. Chương này giải thích chúng làm điều đó như thế nào.

Ta bắt đầu với hai phổ, phổ của ánh nắng và phổ hồng ngoại của Trái Đất, và thấy rằng chúng gần như không chồng lên nhau. Sau đó ta dựng một mô hình khí quyển gồm các lớp cho ánh nắng đi qua và hấp thụ hồng ngoại. Chỉ một lớp như thế đã biến $\qty{255}{K}$ của Chương 2 thành một bề mặt ấm. Một lớp hấp thụ ba phần tư lượng hồng ngoại trả lại đúng $\qty{288}{K}$ của Trái Đất thật. Tiếp đó ta hỏi vì sao cacbon điôxit và hơi nước hấp thụ hồng ngoại còn nitơ và ôxi thì không. Ta đọc các dải hấp thụ của chúng trong một phổ của Trái Đất đo từ vũ trụ. Sau đó ta tìm hiểu vì sao thêm cacbon điôxit vẫn có tác dụng khi phần giữa dải của nó đã đen, và vì sao tác động của nó tăng theo hàm lôgarit. Rồi đến lượt hành tinh đáp lại: không khí, băng và mây của nó thay đổi khi nó nóng lên, còn đại dương làm sự nóng lên chậm lại. Ta so sánh kết quả với sự nóng lên đo được. Một thí nghiệm với nhiệt kế hồng ngoại đo xem bầu trời quang khép lại bao nhiêu phần của cửa sổ.

## Mục tiêu

Sau chương này bạn có thể:

- so sánh phổ của ánh nắng với phổ hồng ngoại của Trái Đất, và dùng định luật Wien tìm đỉnh của mỗi phổ;
- giải thích vì sao khí quyển cho phần lớn ánh nắng đi qua mà lại hấp thụ phần lớn hồng ngoại của mặt đất;
- dựng mô hình một lớp khí quyển, và tìm nhiệt độ của bề mặt và của lớp;
- tìm nhiệt độ bề mặt dưới một lớp xám hấp thụ một phần $\varepsilon$ của hồng ngoại, và tìm giá trị $\varepsilon$ cho $\qty{288}{K}$;
- mở rộng mô hình cho $n$ lớp, và nói nó bỏ qua những gì;
- giải thích vì sao các phân tử có lưỡng cực điện thay đổi khi dao động thì hấp thụ hồng ngoại, và vì sao nitơ và ôxi thì không;
- tìm cách một chùm hồng ngoại yếu dần khi đi trong một chất khí;
- đọc các dải của cacbon điôxit, ôzôn và hơi nước trong một phổ đo từ vũ trụ;
- tìm độ cao phát xạ, và giải thích vì sao một dải đã đen ở phần giữa vẫn gây ra cưỡng bức;
- tìm cưỡng bức của cacbon điôxit từ lượng của nó, và giải thích vì sao mỗi lần nhân đôi thêm cùng một lượng;
- khớp đường cong Keeling bằng một xu hướng và một chu kì năm, và tìm tốc độ tăng của cưỡng bức;
- cộng phản ứng Planck với các phản hồi thành tham số phản hồi khí hậu, và tìm độ nóng lên cân bằng;
- phân biệt độ nóng lên cân bằng với độ nóng lên hiện tại, và mô hình hoá tốc độ nóng lên của hành tinh;
- đo hồng ngoại của bầu trời quang bằng nhiệt kế hồng ngoại, và tìm xem bầu trời khép lại bao nhiêu phần của cửa sổ.

## Bạn đã sẵn sàng chưa?

Chương này dùng định luật Stefan-Boltzmann và nhiệt độ phát xạ của Chương 2, cùng định luật Planck trong Q1. Bạn hãy thử trả lời các câu hỏi. Nếu sai câu nào, bạn đọc lại phần được ghi sau câu đó.

::: check chk:ghg-ready
1. Tìm nhiệt độ phát xạ của Trái Đất, với $S_0 = \qty{1361}{W/m^2}$, suất phản chiếu 0,291 và $\sigma = \qty{5.670e-8}{W/(m^2 K^4)}$. (@eq:ebl-te)
2. Một vật đen phát ra $\qty{390}{W/m^2}$. Tìm nhiệt độ của nó. (T1, @eq:htr-stefan)
3. Định luật Wien cho đỉnh phổ của một vật đen tại $\lambda_\text{max} = b/T$, với $b = \qty{2.898e-3}{m.K}$. Tìm đỉnh phổ khi $T = \qty{1000}{K}$. (Q1, @law:bbr-wien)
4. Giải hệ $2x - y = 0$ và $x - 2y = -3$ để tìm $x$ và $y$.
:::

## Dự đoán

Các tính toán về khí quyển cho thấy khi lượng cacbon điôxit tăng gấp đôi, lượng hồng ngoại rời Trái Đất giảm khoảng $\qty{3.7}{W/m^2}$ [@ramaswamy2001]. Đây là mức giảm lúc đầu, trước khi Trái Đất nóng lên để đáp lại. Trước khi đọc tiếp, bạn hãy đoán xem lần tăng gấp đôi thứ hai, lên bốn lần giá trị ban đầu, sẽ gây ra điều gì. Nó làm hồng ngoại giảm thêm đúng $\qty{3.7}{W/m^2}$, nhiều hơn thế, hay ít hơn? Bạn hãy ghi ra dự đoán của mình kèm một lí do. Mục 3 cho một gợi ý đầu tiên, và Mục 4 sẽ trả lời câu hỏi này.
