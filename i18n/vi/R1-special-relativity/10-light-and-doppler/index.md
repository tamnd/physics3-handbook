---
title: Ánh sáng và hiệu ứng Doppler
source: content/R1-special-relativity/10-light-and-doppler/index.md
source_hash: "7a1ccefd"
translator: agent
reviewed_by: ""
---

::: figure fig:dop-opening {fig=r1-10-opening width=1}
Một ngọn đèn ánh sáng lục, \qty{532}{nm} trong hệ quy chiếu của nó, chuyển động sang phải với tốc độ $0{,}2c$ dọc theo một đường thẳng, đi ngang qua một người quan sát ở bên dưới. Mỗi chấm là một chỗ trên đường thẳng mà từ đó đèn phát ánh sáng tới được người quan sát, và màu của chấm là bước sóng mà người quan sát nhận được. Ba đường mảnh mang ánh sáng phát ở $30°$, $90°$ và $150°$ so với chuyển động, tới nơi với bước sóng \qty{449}{nm}, \qty{543}{nm} và \qty{637}{nm}. Ánh sáng từ đầu trái của dãy chấm tới nơi ở \qty{440}{nm}, ở đầu tím của quang phổ, còn ánh sáng từ đầu phải tới nơi với màu đỏ, ở \qty{646}{nm}. Ánh sáng phát từ điểm ngay phía trên người quan sát tới nơi ở \qty{543}{nm}, dài hơn \qty{532}{nm}, dù lúc đó đèn không tiến lại gần mà cũng không lùi xa người quan sát.
:::

Một ngọn đèn đi ngang qua bạn trên một con đường thẳng với tốc độ bằng một phần năm tốc độ ánh sáng (@fig:dop-opening). Trong hệ quy chiếu của nó, đèn phát ánh sáng lục \qty{532}{nm}. Khi đèn tiến về phía bạn, ánh sáng tới bạn xanh hơn thế, và khi đèn đi xa dần, ánh sáng đỏ hơn. Âm thanh cũng như vậy: tiếng còi của một chiếc ô tô chạy qua trầm xuống. Tới đây, chưa có gì mới.

Bây giờ hãy nhìn ánh sáng mà đèn phát từ điểm ngay phía trên bạn. Lúc đó đèn chuyển động cắt ngang đường nhìn của bạn. Nó không tới gần hơn mà cũng không đi xa hơn, và âm thanh phát từ một điểm như vậy sẽ giữ nguyên cao độ. Ánh sáng tới nơi ở \qty{543}{nm}, dài hơn hai phần trăm so với ánh sáng lúc rời đi. Trong hệ quy chiếu của bạn, đồng hồ của đèn chạy chậm (@eq:tdl-dilation), và ánh sáng là một chiếc đồng hồ: mỗi đỉnh sóng là một tiếng tích tắc.

Sự dịch chuyển của một ngọn đèn đi cắt ngang tầm nhìn của bạn thì nhỏ, còn sự dịch chuyển của ánh sáng khi đèn tới gần và khi đèn đi xa thì lớn. Muốn thấy sự dịch chuyển nhỏ, bạn phải khử những sự dịch chuyển lớn. Năm 1938, Herbert Ives và G. R. Stilwell đã làm được điều đó với các nguyên tử hydro chuyển động trong một ống, và kết quả của họ là phép đo đầu tiên cho thấy đồng hồ của các nguyên tử chuyển động chạy chậm [@ives1938].

Tần số của ánh sáng thay đổi thế nào theo tốc độ và hướng của nguồn? Vì sao ánh sáng của một nguồn nhanh dồn về phía trước, như chùm sáng của đèn pha? Và Ives và Stilwell đã thấy gì năm 1938? Chương này trả lời các câu hỏi đó bằng động lượng bốn chiều của photon. Chương tìm hệ số Doppler dọc theo đường thẳng và ở mọi góc, rồi tìm quang sai của ánh sáng. Sau đó chương chuyển sang thí nghiệm năm 1938 và các phiên bản hiện đại của nó (@sec:dop-ives-stilwell), sang dịch chuyển đỏ của các quasar và những tia vật chất trông như chuyển động nhanh hơn ánh sáng (@sec:dop-astronomy). Một bài thực hành làm việc với tín hiệu của các vệ tinh dẫn đường (@sec:dop-gnss-lab).

Chương này dùng tốc độ của các tín hiệu giữa hai hệ quy chiếu (@eq:twn-signal-rate), phép chuyển hệ của một vectơ bốn chiều (@eq:fvc-boost) và hệ thức giữa năng lượng và động lượng, hệ thức này cho $E = pc$ với một hạt không có khối lượng (@eq:emc-relation).

## Mục tiêu

Sau chương này bạn có thể:

- suy ra hệ số Doppler của ánh sáng dọc theo đường chuyển động, từ các tín hiệu ở Chương 6 và từ động lượng bốn chiều của một photon, và phân biệt nó với sự dịch chuyển của âm thanh;
- suy ra hệ số Doppler ở một góc bất kì, và tính hiệu ứng Doppler ngang như một sự giãn thời gian;
- tìm góc mà theo đó một nguồn chuyển động không cho dịch chuyển nào;
- suy ra quang sai của ánh sáng, và tính hình nón mà một nguồn nhanh phát một nửa số photon của nó vào trong;
- đọc các dịch chuyển của các vạch trong thí nghiệm của Ives và Stilwell như một phép thử sự giãn thời gian;
- tính tốc độ biểu kiến của một tia vật chất trên bầu trời, và giải thích vì sao nó có thể vượt quá $c$;
- đọc dịch chuyển Doppler của một vệ tinh dẫn đường từ điện thoại, và so sánh nó với tốc độ của vệ tinh.

## Bạn đã sẵn sàng chưa?

Chương này dùng các tín hiệu ở Chương 6 và động lượng bốn chiều ở Chương 7 và Chương 8. Hãy thử trả lời các câu hỏi. Nếu sai câu nào, bạn hãy đọc lại @sec:twn-signals, @sec:fvc-four-momentum và @sec:emc-relation.

::: check chk:dop-ready
1. Tìm $\kappa = \sqrt{(1 + \beta)/(1 - \beta)}$ ở $\beta = 0{,}6$ và ở $\beta = 0{,}8$.
2. Một photon có năng lượng \qty{2}{eV}. Tìm động lượng của nó nhân $c$, và tần số của nó với $h = \qty{4.1357e-15}{eV.s}$.
3. Hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}6c$ dọc theo $x$. Trong $S$, một hạt có $E = \qty{10}{GeV}$, $p_x c = \qty{6}{GeV}$ và $p_y c = \qty{8}{GeV}$. Tìm $E'$, $p'_x c$ và $p'_y c$.
4. Một đoàn tàu chạy về phía bạn với tốc độ \qty{30}{m/s}, và còi của nó kêu ở \qty{440}{Hz}. Tốc độ âm thanh là \qty{343}{m/s}. Bạn nghe thấy tần số nào?
:::

## Dự đoán

Một ngọn đèn đi ngang qua bạn với tốc độ $0{,}6c$. Hãy xét ánh sáng mà nó phát từ điểm trên đường đi gần bạn nhất, nơi nó chuyển động thẳng cắt ngang đường nhìn của bạn. Ở điểm đó, đèn không tiến lại gần mà cũng không lùi xa. Trước khi đọc tiếp, hãy đoán màu của ánh sáng đó khi nó tới bạn: màu của chính ngọn đèn, một màu đỏ hơn, hay một màu xanh hơn? Hãy ghi lại một dự đoán và một lí do. @sec:dop-any-angle trả lời câu hỏi này.
