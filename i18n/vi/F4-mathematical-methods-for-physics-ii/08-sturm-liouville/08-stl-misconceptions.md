---
title: Những quan niệm sai
source: content/F4-mathematical-methods-for-physics-ii/08-sturm-liouville/08-stl-misconceptions.md
source_hash: "4a1eabef"
translator: agent
reviewed_by: ""
---

Các hàm sin của Chương 7 để lại vài thói quen, và một số thói quen hỏng ngay khi mật độ hay lực căng thay đổi dọc theo dây. Dưới đây là sáu ý sai phổ biến. Mỗi ý đi kèm mục hoặc bài thực hành trả lời nó.

::: misconception mis:stl-always-sines (Mode của mọi vật dao động đều là hàm sin)
Hàm sin chỉ là mode khi $p$ và $w$ như nhau ở mọi nơi. Sợi xích treo có lực căng tăng dần lên phía trên, và các mode của nó là chuỗi $S(\lambda x)$, tức hàm Bessel $J_0$ của Chương 10 (@sec:stl-form). Trên sợi dây hai mật độ, mỗi nửa mang một hàm sin riêng, với bước sóng khác nhau ở hai bên chỗ nối. Bướu của mode thứ nhất lệch về nửa nặng, nơi sóng ngắn hơn.
:::

::: misconception mis:stl-whole-harmonics (Mode thứ hai luôn có tần số gấp đôi mode thứ nhất)
Tỉ số $2$ thuộc về sợi dây đồng chất có hai đầu cố định. Với sợi xích tỉ số là $\sqrt{7{,}6178/1{,}4458} = 2{,}2954$, và với sợi dây hai mật độ là $2{,}2885$ (@sec:stl-form). Lần chạy mẫu của bài thực hành đọc được $2{,}283$ từ video, sát mô hình trong phạm vi một khung hình (@sec:stl-chain-lab). Hoạ âm cách nhau những bậc nguyên là tính chất của một phương trình, không phải một định luật.
:::

::: misconception mis:stl-plain-overlap (Hai mode luôn có tích phân chồng bằng không)
Tích phân chồng triệt tiêu là tích phân có mang hàm trọng $w$. Với sợi dây hai mật độ, tích phân chồng có trọng số của mode 1 và mode 2 bằng không, nhưng tích phân thường của tích hai mode là \qty{0.14361}{m} (@sec:stl-eigen). Các đa thức Legendre, Hermite và Laguerre mỗi họ cần hàm trọng riêng, và chỉ riêng hàm trọng đã quyết định cả họ (@sec:stl-polynomials).
:::

::: misconception mis:stl-rayleigh-either-side (Đoán thô dạng mode có thể cho tần số quá thấp hoặc quá cao)
Thương Rayleigh của mọi dạng thử nằm bằng hoặc trên giá trị riêng thấp nhất, không bao giờ dưới (@sec:stl-rayleigh). Một dạng sai thêm vào năng lượng của các mode cao hơn, và chúng chỉ làm thương tăng lên. Thanh cứng cho sợi xích tần số cao hơn \qty{1.9}{\%}, và dạng thử $1 - u^2$ cao hơn nhiều, nhưng không dạng thử nào xuống dưới \qty{0.6701}{Hz}.
:::

::: misconception mis:stl-heavy-chain (Sợi xích nặng hơn thì lắc chậm hơn)
Khối lượng trên mỗi mét bị triệt tiêu khỏi phương trình của sợi xích, như khối lượng quả nặng bị triệt tiêu ở con lắc (@sec:stl-form). Chỉ chiều dài và $g$ quyết định chu kì, $T_1 = \qty{1.6684}{s/m^{1/2}} \times \sqrt{L}$, nên sợi xích mắt to và sợi xích bi nhỏ cho cùng kết quả. Điều làm đổi chu kì là khối lượng phân bố ra sao dọc chiều dài. Một hạt ở đầu dưới hạ tần số, vì nó dời khối lượng tới chỗ dao động rộng nhất (@sec:stl-shooting).
:::

::: misconception mis:stl-zero-miss (Phát bắn có độ lệch bằng không là mode mình cần)
Độ lệch bằng không cho một giá trị riêng nào đó, nhưng không phải lúc nào cũng là giá trị mình cần. Một phát bắn cho sợi xích trơn tại $\Lambda = 7{,}6178$ cũng rơi đúng vào móc, với một không điểm trên sợi xích, và đó là mode 2. Số không điểm dọc đường đi cho biết đã tìm ra mode nào (@sec:stl-shooting). Cỡ bước cũng quan trọng: Euler với $20$ bước làm $\lambda_1 L$ lệch $0{,}091$ (@fig:stl-shoot-error).
:::
