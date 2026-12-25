---
title: Hàm Bessel
source: content/F4-mathematical-methods-for-physics-ii/10-bessel/index.md
source_hash: "90a2ebfc"
translator: agent
reviewed_by: ""
---

Gảy một dây đàn guitar, bạn nghe một nốt trong. Các họa âm của nó nằm ở 2, 3 và 4 lần tần số thấp nhất, và tai nghe chúng thành một cao độ. Gõ vào mặt trống cùng cỡ, bạn chỉ nghe một tiếng bịch với chút cao độ mơ hồ. Các họa âm của một mặt trống lí tưởng nằm ở 1,593, 2,136 và 2,295 lần tần số thấp nhất (@fig:bsl-opening). Những con số lạ ấy từ đâu ra? Và vì sao kính thiên văn có gương tròn lại trải mỗi ngôi sao thành một đĩa nhỏ có vân tròn mờ bao quanh?

::: figure fig:bsl-opening {fig=f4-10-opening width=1}
Sáu mode đầu của một mặt trống lí tưởng, tức một màng tròn giữ chặt ở vành. (a) Mỗi mode nhìn từ trên xuống tại một thời điểm: phần nhô lên (màu nhấn) và phần lõm xuống (xám), giữa chúng là các đường nút (nét mảnh). Dưới mỗi mode là cặp số $(n, k)$ của nó và tỉ số giữa tần số của nó với tần số thấp nhất. (b) Tỉ số tần số của mười mode đầu (chấm màu nhấn), đặt cạnh các họa âm 1, 2, 3 và 4 của một dây đàn có cùng nốt thấp nhất (vạch xám). Không mode nào trên mode thấp nhất rơi đúng vào một họa âm.
:::

Câu trả lời bắt đầu từ phép tách biến, như ở Chương 7 và Chương 9. Mặt trống là một đĩa tròn, và vành của nó là đường tròn $r = a$ trong tọa độ cực, nơi một tọa độ giữ cố định. Vì thế phương trình sóng tách được theo $r$ và $\varphi$. Phần theo góc vẫn là một hàm cosin như trước. Phần theo bán kính thỏa mãn một phương trình mới, phương trình Bessel. Nghiệm của nó là các hàm Bessel, dao động lên xuống như một hàm cosin nhỏ dần. Tuy vậy, gần tâm chúng khác mọi hàm cosin, và các không điểm của chúng không cách đều. Chính các không điểm ấy định ra tần số của trống.

Trước hết chương này tách biến phương trình sóng trong một đĩa và trong một hình trụ dài (@sec:bsl-cylinder). Sau đó nó dựng các hàm Bessel từ một chuỗi, tìm dáng của chúng ở xa tâm và tìm các không điểm (@sec:bsl-functions). Vành trống chọn ra các mode, tần số và đường nút của trống (@sec:bsl-drum). Cũng các hàm ấy mô tả sợi xích treo của Chương 8 và quá trình làm nóng một lon dài (@sec:bsl-chain-cylinder). Hàm Bessel cầu, đĩa Airy của kính thiên văn và một bài thực hành với trống thật bằng điện thoại thuộc nửa sau.

Math 3.0 cho các chứng minh. Hàm Bessel có trong math3:N23, còn lí thuyết Sturm-Liouville đứng sau tính trực giao của chúng có trong math3:N12. Ở đây mỗi kết quả kết thúc bằng một tần số, một thời gian hay một góc mà bạn đo được.

## Mục tiêu

Sau chương này bạn có thể:

- tách biến phương trình sóng và phương trình nhiệt trong tọa độ cực và tọa độ trụ, và đi tới phương trình Bessel;
- tính $J_n$ từ chuỗi của nó, dùng dáng của nó ở xa tâm, và tìm các không điểm của nó;
- tìm các mode, tần số và đường nút của một trống tròn, và nói được một cú gõ làm những mode nào ngân lên;
- giải bài toán sợi xích treo và bài toán làm nóng một hình trụ dài bằng $J_0$;
- dùng hàm Bessel cầu cho âm thanh trong một căn phòng tròn hay một quả cầu không khí;
- tìm cỡ của đĩa Airy và góc nhỏ nhất mà một thấu kính tròn phân giải được.

## Bạn đã sẵn sàng chưa?

Chương này dựa trên năm công cụ đã học. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại phần mà câu hỏi nêu tên.

::: check chk:bsl-ready
1. Toán tử Laplace trong tọa độ cực là $\nabla^2 f = f_{rr} + f_r/r + f_{\varphi\varphi}/r^2$. Dùng nó để chứng tỏ $f = r^2\cos 2\varphi$ có $\nabla^2 f = 0$. Kiểm tra lại kết quả trong tọa độ Descartes. (F3, Chương 9, Toán tử Laplace)
2. Một dây đàn dài \qty{65}{cm} truyền sóng với tốc độ \qty{285}{m/s}. Tìm ba tần số đầu của nó. (Chương 7, Dây đàn được gảy)
3. Cộng bốn số hạng đầu của $S(z) = \sum (-z)^k/(k!)^2$ tại $z = 1{,}4458$. Tổng ấy gần không đến mức nào? (Chương 8, Một dạng cho nhiều bài toán)
4. Đưa phương trình $(xX')' - (4/x)X + \lambda xX = 0$ về dạng của @eq:stl-form. Chỉ ra $p$, $q$ và $w$. Hai mode của nó trực giao với hàm trọng nào? (Chương 8, Các mode thực và trực giao)
5. Một mode của thanh nhỏ dần theo $e^{-\lambda t}$ với $\lambda = \qty{2.0e-3}{s^{-1}}$. Sau bao lâu nó còn một phần mười? (Chương 7, Các mode của một thanh)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi về @fig:bsl-predict. Một mặt trống bị gõ một lần bằng dùi, lần đầu ở tâm C, lần sau ở điểm H nằm giữa tâm và vành. Sau cú gõ ở C, những mode nào trong sáu mode của @fig:bsl-opening ngân lên? Sau cú gõ ở H thì những mode nào? @exr:bsl-predict-check trả lời câu này bằng số.

::: figure fig:bsl-predict {fig=f4-10-predict width=0.8}
Một mặt trống bán kính $a$ nhìn từ trên xuống, giữ chặt ở vành. Một chiếc dùi gõ vào nó một lần, hoặc ở tâm C, hoặc ở điểm H nằm giữa tâm và vành.
:::
