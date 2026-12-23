---
title: Phương pháp tách biến
source: content/F4-mathematical-methods-for-physics-ii/07-separation/index.md
source_hash: "b2419ed8"
translator: agent
reviewed_by: ""
---

Dựng một thanh nhôm dài \qty{30}{cm} trong nồi nước giữ ở \qty{70}{°C}, rồi bọc thanh bằng xốp. Dán bốn nhiệt kế lên thanh, ở \qty{7.5}{cm}, \qty{15}{cm}, \qty{22.5}{cm} và ở đỉnh (@fig:sep-opening). Lúc đầu thanh ở nhiệt độ phòng, \qty{20}{°C}. Nhiệt kế thấp nhất nhích lên sau vài giây, còn nhiệt kế ở đỉnh đứng yên gần một phút. Sau mười phút bốn số đo cùng tăng, và khoảng cách từ chúng tới \qty{70}{°C} co lại theo cùng một thừa số sau mỗi phút. Vì sao thanh quên mất lúc đầu nó ra sao, và phải bao lâu nó mới cách nhiệt độ của nước chưa tới một độ?

::: figure fig:sep-opening {fig=f4-07-opening width=1}
Một thanh nhôm được nung từ một đầu. (a) Thanh đứng trong nước giữ ở \qty{70}{°C}, bọc xốp, với bốn cảm biến ở độ cao \qty{7.5}{cm}, \qty{15}{cm}, \qty{22.5}{cm} và \qty{30}{cm} trên mặt nước. (b) Bốn số đo trong nửa giờ, tính bằng các mode của @sec:sep-ends với $D = \qty{9.79e-5}{m^2/s}$. Cảm biến ở đỉnh chỉ tăng \qty{0.5}{K} sau \qty{58.5}{s}, và cách nước chưa tới \qty{1}{K} sau \qty{25.8}{min}.
:::

Câu trả lời là một cách mới để giải phương trình truyền nhiệt của Chương 6. Hãy đoán rằng nhiệt độ là một hình dạng dọc thanh nhân với một hàm của thời gian. Phép đoán chỉ đúng với vài hình dạng đặc biệt, gọi là các mode, và mỗi mode giữ nguyên hình dạng và tắt dần với tốc độ riêng. Mọi trạng thái lúc đầu đều là tổng các mode, nên nghiệm là chính tổng ấy với từng số hạng nhạt dần. Các mode ngắn tắt trước. Chẳng bao lâu chỉ còn lại mode dài nhất, và vì thế bốn khoảng cách co lại cùng nhau.

Các bước ấy cũng giải được sợi dây được gảy, nơi các mode ngân lên thay vì tắt dần, và một tấm phẳng ở trạng thái dừng có một cạnh nóng. Trong mỗi trường hợp việc tính tách thành hai phần dễ. Một phương trình một biến cho các mode, còn một tích phân cho trọng số của mỗi mode trong trạng thái lúc đầu.

Trước hết chương này tìm các mode của một thanh có hai đầu nhúng nước đá, cùng tốc độ của từng mode (@sec:sep-modes). Chuỗi sin khớp được mọi trạng thái lúc đầu, vì các mode trực giao (@sec:sep-series). Các đầu giữ ở nhiệt độ khác thêm một đường thẳng dừng vào các mode, còn các đầu cách nhiệt biến sin thành cosin (@sec:sep-ends). Thanh ở đầu chương có mỗi loại một đầu, và mode chậm nhất của nó trả lời câu hỏi ở trên. Trên sợi dây các mode trở thành các nốt nhạc, và chỗ gảy quyết định phần năng lượng của mỗi mode (@sec:sep-string). Một tấm có một cạnh nóng có các hàm sin dọc theo cạnh và hàm sinh vào trong tấm, và hơi ấm của nó vào sâu chừng nửa bề rộng (@sec:sep-plate). Bài thực hành đo một thanh bằng bốn cảm biến và tách hệ số khuếch tán khỏi độ mất nhiệt qua lớp xốp (@sec:sep-rod-lab).

Math 3.0 cho các chứng minh. Phương pháp tách biến và nghiệm dạng chuỗi của phương trình truyền nhiệt và phương trình sóng có trong math3:N9, còn sự hội tụ của chuỗi Fourier có trong math3:N8. Ở đây mỗi chuỗi được tính tổng cho một thanh hay một sợi dây thật, và mỗi đáp số kết thúc bằng một thời gian hay một nhiệt độ bạn có thể kiểm tra.

## Mục tiêu

Sau chương này bạn có thể:

- tách phương trình truyền nhiệt trên một thanh thành các mode, và tìm tốc độ tắt dần của từng mode;
- khớp một phân bố lúc đầu bằng chuỗi sin Fourier, nhờ tính trực giao của các mode;
- xử lí các đầu giữ ở nhiệt độ cố định bằng một đường thẳng dừng cộng phần quá độ, và các đầu cách nhiệt bằng các mode cosin;
- giải sợi dây được gảy bằng phương pháp tách biến, và chia năng lượng của nó cho các mode;
- giải phương trình Laplace trong một hình chữ nhật có một cạnh nóng;
- đo hệ số khuếch tán và độ mất nhiệt của một thanh bằng bốn cảm biến và hai phép khớp.

## Bạn đã sẵn sàng chưa?

Chương này dựa trên ba công cụ đã gặp. Chuỗi Fourier lấy từ F3, Chương 14, còn các mode của dây từ M2, Chương 8. Phương trình truyền nhiệt, phương trình sóng và các điều kiện biên của chúng lấy từ Chương 6. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc lại phần mà câu hỏi chỉ ra.

::: check chk:sep-ready
1. Tìm $\int_0^{2\pi} \sin^2 x\,\mathrm{d}x$ và $\int_0^{2\pi} \sin x\,\sin 2x\,\mathrm{d}x$. (F3, Chương 14, Các hệ số)
2. Sóng vuông giữa $+1$ và $-1$ có chuỗi sin $(4/\pi)(\sin x + \tfrac{1}{3}\sin 3x + \dots)$. Hoạ âm thứ nhất mang bao nhiêu phần công suất của nó? (F3, Chương 14, Công suất trong các hoạ âm)
3. Một sợi dây dài \qty{0.65}{m} truyền sóng với tốc độ \qty{420}{m/s}. Tìm tần số của ba mode đầu tiên. (M2, Chương 8, Các mode của dây)
4. Với $T(x, t) = e^{-4t}\sin 2x$, tìm $\partial T/\partial t$ và $\partial^2 T/\partial x^2$. Hệ số khuếch tán $D$ nào làm nó thành nghiệm của phương trình truyền nhiệt? (Chương 6, Khuếch tán và nhiệt)
5. Một đầu thanh được bọc xốp. Điều kiện biên nào đúng ở đó? (Chương 6, Điều kiện cho đúng một đáp số)
:::

## Dự đoán

::: figure fig:sep-predict {fig=f4-07-predict width=1}
(a) Nhiệt độ dọc một thanh dài \qty{30}{cm} có hai đầu nhúng nước đá: một chỗ lồi rộng với một gợn nhỏ trên đó. (b) Bốn hình dạng \qty{10}{s} sau, vẽ theo thứ tự xáo trộn thành 1 tới 4. Ở 1, chỗ lồi và gợn cùng thấp đi theo một thừa số. Ở 2, gợn đã mất và chỗ lồi thấp đi một chút. Ở 3, chỗ lồi đã mất và còn lại gợn. Ở 4, phân bố giữ nguyên nhưng dời sang phải.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn cho câu hỏi về @fig:sep-predict. Thanh sẽ có hình dạng nào về sau, và vì sao? @exr:sep-predict-check trả lời câu hỏi này bằng các con số.
