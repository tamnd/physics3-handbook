---
title: Chuyển động quay quanh một trục cố định
source: content/M1-mechanics/08-rotation/index.md
source_hash: "c1c7a1df"
translator: agent:m1ch08
reviewed_by: ""
---

::: figure fig:rolling-race-opening {fig=m1-08-opening-rolling-race width=1}
Bốn vật có cùng bán kính lăn từ trạng thái nghỉ xuống bốn tấm ván giống nhau, dài $\qty{1.0}{m}$ và nghiêng $\qty{10}{°}$: một lon súp đầy, một quả cầu đặc, một lon rỗng và một vành mỏng. Các vòng tròn mờ cho biết vị trí của mỗi vật sau mỗi $\qty{0.2}{s}$, và vật đậm cho biết vị trí của nó khi lon đầy đến cuối ván. Thời gian ghi bên phải được tính từ lí thuyết của chương này. Lon đầy thắng, và vành về cuối.
:::

Đặt một tấm ván nghiêng một góc nhỏ và cho bốn vật tròn lăn xuống cạnh nhau. Đó là một lon súp đầy, một quả cầu đặc, một lon rỗng và một vành cắt từ một đoạn ống. Các vật có bán kính gần bằng nhau. Trước khi thử, hãy đoán thứ tự về đích. Phần lớn mọi người nghĩ rằng vật nặng sẽ thắng, hoặc thứ tự là ngẫu nhiên. Không phải vậy. Mỗi lần chạy cuộc đua, thứ tự đều như nhau, như @fig:rolling-race-opening cho thấy. Lon đầy thắng, quả cầu về nhì, lon rỗng về ba và vành về cuối. Một lon đầy và một lon rỗng cùng kích thước không về đích cùng lúc. Vì sao lon đầy lăn nhanh hơn lon rỗng?

Một vật lăn chuyển động theo hai cách cùng một lúc. Tâm của nó đi xuống dốc, và vật quay quanh tâm. Sự rơi cung cấp năng lượng cho cả hai chuyển động. Phần năng lượng đi vào chuyển động quay không đưa vật xuống dốc, nên một vật cần nhiều năng lượng để quay thì đi chậm. Chương này tìm xem chuyển động quay cần bao nhiêu năng lượng. Câu trả lời là một tính chất của vật và trục quay, đó là mômen quán tính. Nó phụ thuộc vào vị trí của khối lượng: khối lượng ở xa trục cần nhiều năng lượng hơn nhiều so với khối lượng ở gần trục. Súp trong lon đầy là một điều bất ngờ. Súp gần như không quay theo lon, nên phần lớn khối lượng của hộp đi xuống dốc mà không quay.

Chương này bắt đầu với một vật quay quanh một trục cố định. Chương định nghĩa góc, vận tốc góc và gia tốc góc, và tìm mômen quán tính của nhiều vật bằng tích phân. Sau đó chương đưa ra định luật chuyển động của chuyển động quay: mômen của các lực quyết định gia tốc góc, giống như lực quyết định gia tốc trong định luật 2 Newton.

## Mục tiêu

Sau chương này, bạn có thể:

- dùng tọa độ góc, vận tốc góc và gia tốc góc, và liên hệ chúng với tốc độ và gia tốc của một điểm trên vật quay;
- tính mômen quán tính của một vật bằng một tổng hoặc một tích phân, và bằng định lí trục song song và định lí trục vuông góc;
- tính mômen của một lực đối với một điểm và đối với một trục, và dùng $\tau = I\alpha$ cho một vật quay quanh trục cố định;
- dự đoán thứ tự và thời gian của một cuộc đua lăn với sai số 3 phần trăm, và đo chúng.

## Bạn đã sẵn sàng chưa?

Chương này dùng chuyển động tròn ở Chương 2, khối tâm ở Chương 5, và động năng và công ở Chương 6. Từ Toán 3.0, chương dùng tích có hướng và tích phân trong tọa độ cực và tọa độ cầu. Hãy thử trả lời các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại phần được nêu sau câu hỏi.

::: check chk:rotation-ready
1. Một điểm chuyển động trên đường tròn bán kính $\qty{2.0}{m}$ với tốc độ không đổi $\qty{3.0}{m/s}$. Độ lớn gia tốc của nó là bao nhiêu, và gia tốc hướng về đâu? (Chương 2, @eq:acceleration-parts)
2. Hai khối lượng $\qty{1.0}{kg}$ và $\qty{3.0}{kg}$ nằm tại $x = 0$ và $x = \qty{2.0}{m}$. Khối tâm của chúng ở đâu? (Chương 5, @def:centre-of-mass)
3. Một vật $\qty{2.0}{kg}$ chuyển động với tốc độ $\qty{3.0}{m/s}$. Động năng của nó là bao nhiêu? (Chương 6, @def:kinetic-energy)
4. Tính $\mathbf{a}\times\mathbf{b}$ với $\mathbf{a} = (1, 0, 0)$ và $\mathbf{b} = (0, 1, 0)$, và độ lớn của $\mathbf{a}\times\mathbf{b}$ với hai vectơ có độ lớn 2 và 3 hợp với nhau góc $\qty{30}{°}$. (math3:A1, Chương 1)
5. Tính $\int_0^R 2\pi r^3\,\mathrm{d}r$. Trong tọa độ cực, diện tích của vành mỏng giữa hai bán kính $r$ và $r + \mathrm{d}r$ là bao nhiêu? (math3:N2, Chương 11)
:::

## Dự đoán

Một quả cầu đặc và một vành mỏng có cùng khối lượng và cùng bán kính. Chúng bắt đầu từ trạng thái nghỉ, cạnh nhau ở đỉnh một con dốc, và lăn không trượt xuống dốc, như @fig:predict-ball-ring cho thấy.

::: figure fig:predict-ball-ring {fig=m1-08-predict-ball-ring width=0.7}
Một quả cầu đặc và một vành có cùng khối lượng và bán kính ở đỉnh một con dốc, sẵn sàng lăn xuống từ trạng thái nghỉ.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn. Vật nào đến chân dốc trước, hay chúng đến cùng lúc? Câu trả lời của bạn có thay đổi không nếu quả cầu làm bằng chì và vành làm bằng nhựa? @sec:rolling cho câu trả lời, và @sec:moment-of-inertia cho ý chính.
