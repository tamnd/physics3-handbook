---
title: Điện trường
source: content/E1-electricity-and-magnetism/02-electric-field/index.md
source_hash: "6a09c06f"
translator: agent:e1ch02
reviewed_by: ""
---

::: figure fig:efl-opening {fig=e1-02-opening width=1 interactive=fieldlines-map}
Các đường sức điện của một điện tích $+2q$ và một điện tích $-q$, được tính từ định luật Coulomb. Có hai mươi bốn đường đi ra từ $+2q$. Mười hai đường trong số đó kết thúc trên $-q$, còn mười hai đường kia đi ra rất xa, nên khi nhìn từ xa cặp điện tích này giống như một điện tích $+q$. Ở bên phải $-q$, tại vòng tròn rỗng, điện trường bằng không. Đường cong nét đứt màu xám đi qua điểm này chia các đường kết thúc trên $-q$ với các đường đi ra xa. Mỗi mũi tên cho biết hướng của lực tác dụng lên một điện tích dương nhỏ đặt tại chỗ đó.
:::

Trong một bảo tàng khoa học, một em bé đặt tay lên vòm kim loại của một máy phát tĩnh điện đã tích điện, và tóc em dựng đứng lên, xòe ra. Không có gì chạm vào tóc, nhưng mỗi sợi tóc đều chịu một lực. Một quả bóng bay nhiễm điện hút những mẩu giấy nhỏ cách nó vài xentimét, và một đám mây giông hút các điện tích trong mặt đất ở bên dưới cách một kilômét. Ở Chương 1, định luật Coulomb cho độ lớn và hướng của lực giữa hai điện tích. Định luật đó không nói một điện tích ở chỗ này đẩy được một điện tích ở chỗ kia qua khoảng không bằng cách nào, cũng không nói lực đẩy đến nhanh đến đâu khi một điện tích chuyển động.

Chương này đưa ra câu trả lời của vật lí hiện đại. Mỗi điện tích làm thay đổi không gian xung quanh nó: nó tạo ra một điện trường ở đó. Một điện tích thứ hai chịu tác dụng của điện trường tại chính chỗ của nó, và chỉ tại chỗ đó. @fig:efl-opening là một bản đồ điện trường của hai điện tích. Các đường bắt đầu trên điện tích dương. Chúng kết thúc trên điện tích âm hoặc đi ra rất xa, chúng không bao giờ cắt nhau, và ở chỗ chúng nằm sít nhau thì điện trường mạnh. Bạn có thể tính bản đồ này từ định luật Coulomb, và đọc từ bản đồ hướng của lực tác dụng lên một điện tích nhỏ cũng như chỗ điện trường bằng không.

Lúc đầu, điện trường là một cách để sắp xếp việc tính lực. Về sau trong chương, điện trường có đời sống riêng của nó: khi một điện tích chuyển động, sự thay đổi của điện trường của nó truyền ra xa với tốc độ ánh sáng, nên trong một khoảng thời gian ngắn, điện trường tại một điểm ở xa vẫn còn cho thấy chỗ cũ của điện tích. Ở Chương 13, những thay đổi truyền đi đó của điện trường chính là ánh sáng.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa điện trường là lực tác dụng lên một đơn vị điện tích thử, và tính điện trường của một hệ điện tích điểm bằng nguyên lí chồng chất;
- vẽ và đọc bản đồ đường sức điện, và dùng mật độ của các đường làm hình ảnh cho độ mạnh của điện trường;
- tính điện trường của một lưỡng cực bằng nguyên lí chồng chất và điện trường của một đường thẳng, một vòng tròn, một đĩa và một mặt phẳng bằng tích phân, và kiểm tra mỗi kết quả trong các trường hợp giới hạn của nó;
- tính chuyển động của một điện tích trong điện trường đều, cùng mômen lực và năng lượng của một lưỡng cực trong điện trường;
- dùng điện trường mà tại đó không khí bị đánh thủng để ước lượng điện tích tạo ra tia lửa điện từ tay nắm cửa;
- đo cách điện trường của một quả bóng bay nhiễm điện giảm theo khoảng cách, bằng một dụng cụ đo làm từ vỏ lon nước ngọt.

## Bạn đã sẵn sàng chưa?

::: check chk:efl-ready
1. Hai quả cầu nhỏ cách nhau \qty{10}{cm}, mỗi quả mang điện tích $+\qty{3.0}{nC}$. Tìm độ lớn của lực giữa chúng, và cho biết lực đó kéo chúng lại gần nhau hay đẩy chúng ra xa nhau. Nếu bạn chưa chắc, hãy đọc lại Chương 1.
2. Cộng hai vectơ $(3, 0)$ và $(0, 4)$. Cho biết độ dài của tổng và góc của nó với trục $x$.
3. Tìm $\int_0^1 x\,(x^2 + 1)^{-3/2}\,\mathrm{d}x$ bằng phép đổi biến $u = x^2 + 1$. math3:N1, Chương 10 đến 12, trình bày tích phân và phép đổi biến.
4. Khai triển $(1 + x)^{-2}$ đến bậc nhất theo $x$ nhỏ, và so sánh kết quả với giá trị đúng tại $x = 0{,}01$. math3:N1, Chương 9, trình bày khai triển Taylor.
:::

Đáp số có trong phần lời giải ở cuối chương.

## Dự đoán

::: figure fig:efl-predict {fig=e1-02-predict width=0.8}
Một điện tích $+q$ và một điện tích $-q$ cách nhau \qty{10}{cm}. Điểm M nằm chính giữa hai điện tích, và điểm P ở phía trên M cách M \qty{5}{cm}.
:::

@fig:efl-predict cho thấy một điện tích $+q$ và một điện tích $-q$ có cùng độ lớn. Hãy ghi lại câu trả lời của bạn trước khi đọc tiếp. Điện trường tại trung điểm M có bằng không không, vì hai điện tích có cùng độ lớn? Nếu không bằng không thì nó hướng về phía nào? Tại P, ở phía trên M, điện trường hướng về phía nào? @ex:efl-midway trả lời câu hỏi cho điểm M, và @sec:efl-dipole trả lời cho điểm P.
