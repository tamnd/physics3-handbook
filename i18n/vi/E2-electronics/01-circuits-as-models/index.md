---
title: Mạch điện là những mô hình
source: content/E2-electronics/01-circuits-as-models/index.md
source_hash: "d0d888f4"
translator: agent
reviewed_by: ""
---

::: figure fig:ckt-opening {fig=e2-01-opening width=1}
Một cục pin 9 V mới, một vôn kế mắc giữa hai cực của nó và một điện trở tải $R$ được một khoá nối vào trong vài giây. Đồ thị cho số chỉ theo cường độ dòng điện khi không có tải và với các tải $\qty{1000}{Ω}$, $\qty{470}{Ω}$, $\qty{220}{Ω}$, $\qty{100}{Ω}$ và $\qty{47}{Ω}$. Các số chỉ được mô phỏng từ một mô hình của pin với $\mathcal{E} = \qty{9.40}{V}$ và $r = \qty{4.0}{Ω}$; chúng nằm trên một đường thẳng.
:::

Hãy lấy một cục pin 9 V mới và một đồng hồ vạn năng. Đặt đồng hồ ở thang vôn một chiều (DC) và chạm hai que đo vào hai cực của pin. Đồng hồ chỉ hơn chín vôn một chút, khoảng $\qty{9.4}{V}$ với một cục pin kiềm mới. Bây giờ hãy nối một điện trở $\qty{100}{Ω}$ vào hai cực và đọc lại. Số chỉ giảm xuống khoảng $\qty{9.0}{V}$. Với $\qty{47}{Ω}$, nó giảm thêm, còn khoảng $\qty{8.7}{V}$. Bỏ điện trở ra, số chỉ trở lại như cũ. Pin không hết điện trong vài giây đó. Nó cho một hiệu điện thế thấp hơn trong lúc nó cho dòng điện, và nó cho dòng càng lớn thì hiệu điện thế của nó càng thấp (@fig:ckt-opening).

E1 đã gặp điều này ở @sec:cur-emf, với một nguồn có suất điện động $\mathcal{E}$ và điện trở trong $r$. Chương này biến ý tưởng đó thành công cụ đầu tiên của điện tử học. Một cục pin, một điện trở, một sợi dây, một đồng hồ đo: không cái nào là vật đơn giản như sơ đồ mạch vẽ. Mỗi sơ đồ là một mô hình, một tập các quy tắc giữa dòng điện và hiệu điện thế, đúng trong một phạm vi nào đó. Một mô hình tốt đủ đơn giản để giải, và đủ gần với linh kiện thật cho câu hỏi mà bạn đặt ra.

Chương này dựng các mô hình mà phần còn lại của tập sách dùng đến. Nó bắt đầu với các linh kiện: dây dẫn, điện trở, các nguồn lí tưởng và cục pin, cùng một cách tìm dòng điện qua một tải không tuân theo định luật Ohm. Sau đó nó tìm mọi hiệu điện thế trong một mạng điện bằng một phương trình cho mỗi nút. Tiếp theo, nó chỉ ra rằng mọi mạng gồm các nguồn và điện trở, nhìn từ hai cực của nó, đều hoạt động như một nguồn với một điện trở, và hai phép đo là đủ để tìm cả hai. Điều đó trả lời câu hỏi ở đầu chương cho mọi mạch có hai cực, không chỉ cho cục pin. Cũng mạng ấy có thể vẽ thành một nguồn dòng song song với một điện trở, và việc chuyển qua lại giữa hai dạng giúp rút gọn mạng rất nhanh. Cuối cùng, chương dùng chính các mô hình này cho đồng hồ vạn năng, để biết một số chỉ đáng tin đến đâu, và một bài thực hành ở nhà tìm mạch tương đương của một cục pin và của một chiếc hộp kín.

Chương này dùng định luật Ohm, suất điện động và điện trở trong, các quy tắc Kirchhoff, mạch chia điện áp và các đồng hồ đo của E1, Chương 6, và sự chồng chất của các trường ở E1, Chương 1. Nó dùng một hệ hai hoặc ba phương trình tuyến tính, như trong M1.

## Mục tiêu

Sau chương này, bạn có thể:

- mô hình hoá một linh kiện bằng một quy tắc giữa dòng điện và hiệu điện thế của nó, và nói quy tắc đó đúng trong phạm vi nào;
- dùng các nguồn áp và nguồn dòng lí tưởng, dây dẫn và mạch hở làm mô hình, và mô hình hoá một cục pin bằng một nguồn lí tưởng với một điện trở;
- tìm điểm làm việc của một nguồn và một tải, kể cả với một tải không tuân theo định luật Ohm, bằng một đường tải;
- viết các phương trình nút của một mạng gồm điện trở và nguồn, với một nút gốc và các điện dẫn, rồi giải chúng bằng tay và dưới dạng ma trận;
- cân bằng một cầu Wheatstone, và nói vì sao nó đo một thay đổi nhỏ tốt hơn một vôn kế đứng riêng;
- thay một mạng tuyến tính nhìn từ hai cực bằng mạch tương đương Thévenin của nó, và tìm hai con số của mạch đó từ hai phép đo;
- tìm công suất mà một mạng cho một tải bất kì, và tải nhận công suất lớn nhất;
- thay một mạng bằng mạch tương đương Norton của nó, và rút gọn một mạch hình thang gồm các nguồn và điện trở bằng phép biến đổi nguồn;
- mô hình hoá một đồng hồ vạn năng bằng điện trở vào của nó, tìm sai số do tải và sụt áp trên đồng hồ của một số chỉ rồi hiệu chỉnh chúng, và cho độ bất định của một số chỉ từ bảng thông số;
- đo mạch tương đương Thévenin của một cục pin và của một chiếc hộp kín, rồi kiểm tra mô hình bằng một tải nữa.

## Bạn đã sẵn sàng chưa?

Chương này dùng định luật Ohm, hiệu điện thế giữa hai cực của một nguồn, các điện trở mắc nối tiếp và song song, mạch chia điện áp và quy tắc nút. Hãy thử các câu hỏi. Nếu có câu trả lời sai, hãy đọc lại E1, Chương 6: @eq:cur-ohm, @eq:cur-terminal, @eq:cur-series, @eq:cur-parallel, @eq:cur-divider và @eq:cur-junction.

::: check chk:ckt-ready
1. Một điện trở $\qty{470}{Ω}$ có dòng $\qty{12}{mA}$ chạy qua. Tìm hiệu điện thế giữa hai đầu nó và công suất nó tiêu thụ.
2. Một cục pin có $\mathcal{E} = \qty{9.0}{V}$ và $r = \qty{2.0}{Ω}$. Tìm dòng điện và hiệu điện thế giữa hai cực của nó với một tải $\qty{100}{Ω}$.
3. Tìm điện trở của hai điện trở $\qty{10}{kΩ}$ mắc song song, và của cặp đó mắc nối tiếp với một điện trở thứ ba $\qty{10}{kΩ}$.
4. Một mạch chia điện áp có $R_1 = \qty{2.0}{kΩ}$ ở trên và $R_2 = \qty{1.0}{kΩ}$ ở dưới, mắc vào $\qty{9.0}{V}$. Tìm hiệu điện thế ra của nó khi không có tải, và khi có một tải $\qty{1.0}{kΩ}$ mắc song song với $R_2$.
5. Bốn dây dẫn gặp nhau tại một nút. Các dòng $\qty{2.0}{A}$ và $\qty{0.5}{A}$ đi vào qua hai dây, và $\qty{1.2}{A}$ đi ra qua dây thứ ba. Dòng nào chạy trong dây thứ tư, và theo chiều nào?
:::

## Dự đoán

::: figure fig:ckt-predict {fig=e2-01-predict width=0.8}
Một hộp kín có hai cực. Bên trong là các cục pin và điện trở mà bạn không nhìn thấy. Một vôn kế mắc giữa hai cực chỉ $\qty{6.0}{V}$ khi không nối gì khác, và $\qty{4.0}{V}$ khi có một điện trở $\qty{1.0}{kΩ}$ mắc giữa hai cực.
:::

Trước khi đọc tiếp, hãy nhìn @fig:ckt-predict. Một người bạn đã đóng kín vài cục pin và điện trở trong một hộp, với hai cực ở bên ngoài. Hộp chỉ $\qty{6.0}{V}$ trên một vôn kế tốt, và $\qty{4.0}{V}$ khi có một điện trở $\qty{1.0}{kΩ}$ mắc giữa hai cực. Nó sẽ chỉ bao nhiêu với một điện trở $\qty{2.0}{kΩ}$? Hãy viết ra một con số và một lí do. Có một công suất lớn nhất mà hộp có thể cho một điện trở, bất kể giá trị của điện trở, hay không? @sec:ckt-thevenin trả lời cả hai câu hỏi, mà không cần mở hộp.
