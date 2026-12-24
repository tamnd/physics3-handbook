---
title: Bài toán Sturm-Liouville
source: content/F4-mathematical-methods-for-physics-ii/08-sturm-liouville/index.md
source_hash: "59ea82ba"
translator: agent
reviewed_by: ""
---

Treo một sợi xích nhẹ dài \qty{80}{cm} lên một cái móc, chẳng hạn loại xích bi dùng cho nút bồn tắm. Kéo đầu dưới lệch đi một chút rồi buông tay. Sợi xích lắc gần như giữ một dạng, mỗi lần mất \qty{1.49}{s}, và nó cong đi khi lắc (@fig:stl-opening). Giờ hãy giữ đầu trên và lắc qua lắc lại, mỗi lần nhanh hơn một chút. Gần \qty{1.54}{Hz} sợi xích có dạng thứ hai, với một điểm đứng yên cách đầu dưới chừng \qty{15}{cm}. Trên một sợi dây đồng đều, mode thứ hai có tần số gấp đôi mode thứ nhất, nhưng trên sợi xích nó gấp 2,30 lần. Các mode của xích không phải là hàm sin. Tính chất nào của phương trình vẫn làm chúng thực và trực giao, và làm sao ước lượng mode thấp nhất mà không cần giải?

::: figure fig:stl-opening {fig=f4-08-opening width=1}
Sợi xích nhẹ dài \qty{80}{cm} treo trên móc, ở hai mode đầu, tính từ phương trình của @sec:stl-form. Độ cao đo từ đầu dưới lên, và độ lệch ngang được vẽ lớn hơn nhiều so với thực tế. (a) Mode thứ nhất ở \qty{0.670}{Hz}, tại hai vị trí lệch xa nhất (màu nhấn); đầu dưới chuyển động nhiều nhất. (b) Mode thứ hai ở \qty{1.538}{Hz}, với một điểm đứng yên cách đầu dưới \qty{15.2}{cm}. Một sợi dây đồng đều sẽ có mode thứ hai ở tần số gấp đôi tần số thứ nhất.
:::

Để trả lời, ta lùi lại một bước so với Chương 7. Ở đó phương trình sau khi tách biến luôn là $X'' = -k^2 X$, và các mode là hàm sin. Một sợi dây có hai mật độ, một sợi xích treo và một thanh có tiết diện thay đổi cho những phương trình khác với những mode khác. Vậy mà tất cả có chung một dạng, dạng của bài toán Sturm-Liouville, và dạng ấy là đủ. Nó làm các tần số thực và các mode trực giao, với một hàm trọng trong tích phân. Nó cũng cho ngay một cận trên của tần số thấp nhất.

Trước hết chương này đưa ba bài toán về dạng đó (@sec:stl-form). Dạng ấy làm các giá trị riêng thực và các mode trực giao có trọng số, và nó quyết định số không điểm của từng mode (@sec:stl-eigen). Khi đó mọi trạng thái lúc đầu là tổng các mode, với các trọng số lấy từ tích phân chồng, như trong chuỗi sin (@sec:stl-expansion). Một dạng đoán trước cho một cận trên của giá trị riêng thấp nhất, đó là thương Rayleigh (@sec:stl-rayleigh). Một thanh cứng là một phép đoán như thế cho sợi xích, và nó lắc nhanh hơn \qty{1.9}{\%}. Các đa thức Legendre, Hermite và Laguerre là các mode của những bài toán khác cùng loại. Máy tính tìm các mode của bất kì sợi xích nào bằng phương pháp bắn, và một bài thực hành quay phim sợi xích để kiểm tra chúng.

Math 3.0 cho các chứng minh. Lí thuyết bài toán Sturm-Liouville có trong math3:N12, định lí phổ đứng sau nó có trong math3:N9, còn các đa thức trực giao có trong math3:N23. Ở đây mỗi kết quả được dùng cho một sợi xích hay sợi dây thật, và mỗi đáp số kết thúc bằng một tần số bạn có thể đo.

## Mục tiêu

Sau chương này bạn có thể:

- đưa phương trình của sợi dây có mật độ thay đổi, sợi xích treo và thanh có tiết diện thay đổi về dạng Sturm-Liouville;
- dùng tính thực của các giá trị riêng, tính trực giao có trọng số của các mode và số không điểm của chúng;
- khai triển một dạng lúc đầu theo các mode, và đọc sai số bình phương trung bình của một tổng riêng;
- ước lượng giá trị riêng thấp nhất bằng thương Rayleigh của một dạng thử;
- nhận ra các đa thức Legendre, Hermite và Laguerre là các mode, mỗi họ trực giao với hàm trọng riêng;
- tìm các giá trị riêng của mọi bài toán như thế bằng phép bắn và phép chia đôi, và kiểm tra cỡ bước;
- đo chu kì và mode thứ hai của một sợi xích treo từ video.

## Bạn đã sẵn sàng chưa?

Chương này dựa trên bốn công cụ đã học. Tích phân từng phần và giá trị riêng lấy từ F3, con lắc vật lí từ M2, và các mode tách biến từ Chương 7. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại phần mà câu hỏi nêu tên.

::: check chk:stl-ready
1. Với hai hàm $u$ và $v$ trên $0 \le x \le L$, hãy chứng tỏ $\int_0^L (u''v - uv'')\,\mathrm{d}x = \bigl[u'v - uv'\bigr]_0^L$. (F3, Chương 3, Tích phân từng phần)
2. Tìm các giá trị riêng và vectơ riêng của ma trận đối xứng có các hàng $(2, 1)$ và $(1, 2)$. Kiểm tra rằng các vectơ riêng vuông góc với nhau. (F3, Chương 11, Trị riêng thực, vectơ riêng vuông góc)
3. Một thanh cứng đồng chất dài \qty{80}{cm} dao động quanh một đầu, với $I = mL^2/3$. Tìm chu kì khi thanh lắc nhỏ. (M2, Chương 1, Con lắc vật lí)
4. Tách biến $\partial T/\partial t = D\,\partial^2 T/\partial x^2$ trên một thanh có hai đầu ở \qty{0}{°C}. Phần phụ thuộc vào $x$ tuân theo phương trình nào, và những dạng nào khớp với hai đầu? (Chương 7, Phép đoán dạng tích)
5. Một sợi dây căng với lực \qty{4.0}{N} có khối lượng \qty{1.0}{g} trên mỗi mét. Tìm tốc độ sóng, và tần số của mode thứ nhất của một đoạn \qty{1.0}{m} giữ ở hai đầu. (M2, Chương 8, Các mode của dây)
:::

## Dự đoán

::: figure fig:stl-predict {fig=f4-08-predict width=1}
Một sợi dây dài \qty{1.0}{m}, giữ ở hai đầu, nửa trái là sợi dây nhẹ và nửa phải là sợi dây nặng gấp bốn lần trên mỗi mét (nét đậm). Ba dạng có thể có của mode thứ nhất. Ở A cái bướu nghiêng về nửa nhẹ, ở B nó đối xứng qua chỗ nối, và ở C nó nghiêng về nửa nặng.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi về @fig:stl-predict. Dạng nào là mode thứ nhất, A, B hay C? Tần số của nó gần tần số của sợi dây làm toàn bằng dây nhẹ hơn, hay toàn bằng dây nặng? @exr:stl-predict-check trả lời câu này bằng số.
