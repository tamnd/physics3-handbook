---
title: Điện từ học và thuyết tương đối
source: content/R1-special-relativity/11-electromagnetism-and-relativity/index.md
source_hash: "a2bd08fe"
translator: agent
reviewed_by: ""
---

::: figure fig:emr-opening {fig=r1-11-opening width=1}
Một điện tích dương $q$ ở cạnh một dây dẫn thẳng dài mang dòng điện $I$ chạy sang phải, vẽ trong hai hệ quy chiếu. Các chấm trên một hàng là các ion dương của dây, còn các vòng tròn rỗng là các electron tự do của dây. (a) Hệ của dây. Các ion đứng yên, các electron trôi sang trái, và hai hàng có cùng khoảng cách giữa các hạt, nên dây trung hòa. Điện tích chuyển động sang phải với tốc độ $u$. Dòng điện tạo ra từ trường $\mathbf{B}$, và lực từ $\mathbf{F}$ tác dụng lên điện tích hướng về phía dây. (b) Hệ của điện tích. Các ion chuyển động sang trái với tốc độ $u$, còn các electron chuyển động sang trái nhanh hơn. Các electron nằm sít nhau hơn các ion, nên dây mang một điện tích âm. Điện trường $\mathbf{E}'$ của dây kéo điện tích, lúc này đứng yên, về phía dây bằng lực $\mathbf{F}'$. Hình vẽ phóng đại rất nhiều sự chênh lệch giữa các khoảng cách.
:::

Hai dây dẫn dài song song mang dòng điện cùng chiều thì hút nhau (E1, @sec:bsv-parallel-wires). Mỗi dây đều trung hòa: trên mỗi đơn vị dài, điện tích âm bằng điện tích dương. Trong một dây đồng tiết diện một milimét vuông mang dòng một ampe, các electron tự do trôi với tốc độ \qty{7.4e-5}{m/s}, chưa tới một phần mười milimét mỗi giây (@ex:cur-drift-copper). Vậy mà hai dây như thế, đặt cách nhau một mét, hút nhau với lực \qty{2e-7}{N} trên mỗi mét (@eq:bsv-parallel-force). Cho tới năm 2019, lực này dùng để định nghĩa ampe.

E1 gọi lực này là lực từ, và cho từ trường một định luật riêng. Chương 2 đã gặp một điều khó hiểu trong cách chia ấy (@sec:pst-postulates). Một nam châm tiến về phía một cuộn dây và một cuộn dây tiến về phía một nam châm cho cùng một dòng điện. Thế nhưng lí thuyết mô tả hai trường hợp bằng hai cách nói khác nhau: một bên là điện trường, một bên là lực từ. Einstein coi sự bất đối xứng ấy là dấu hiệu cho thấy hai trường không phải là hai thứ tách rời.

Hãy nhìn một điện tích ở cạnh một dây có dòng điện từ hệ quy chiếu mà trong đó điện tích đứng yên (@fig:emr-opening). Trong hệ ấy, điện tích không chịu lực từ, vì nó không chuyển động. Nếu nó vẫn tăng tốc về phía dây thì nguyên nhân trong hệ ấy phải là một điện trường, và dây phải mang điện. Sự co độ dài tạo ra điện tích đó. Trong hệ của điện tích, hàng ion và hàng electron chuyển động với các tốc độ khác nhau, nên chúng co lại theo những mức khác nhau. Với một điện tích chuyển động với tốc độ \qty{1e6}{m/s} bên cạnh dây đồng nói trên, độ chênh lệch chỉ bằng $8 \times 10^{-16}$ điện tích của mỗi hàng. Ta vẫn cảm nhận được nó vì một dây dẫn chứa một lượng điện tích rất lớn của mỗi dấu: mỗi mét của dây đồng nói trên có \qty{1.4e4}{C} electron tự do.

Vì sao một dây trung hòa trong hệ này lại mang điện trong hệ khác? Trường của một điện tích chuyển động gần bằng tốc độ ánh sáng trông ra sao? Điện trường và từ trường thay đổi thế nào từ hệ này sang hệ khác, và mọi người quan sát đồng ý với nhau về điều gì? Chương này trả lời các câu hỏi đó bằng công cụ của Chương 3 và Chương 4. Chương tìm lực tác dụng lên một điện tích cạnh dây dẫn trong hai hệ, trường của một điện tích chuyển động, và quy tắc biến đổi $\mathbf{E}$ và $\mathbf{B}$ qua một phép chuyển hệ. Sau đó chương tìm hai đại lượng của trường mà mọi hệ đều có chung, và một bài thực hành quan sát nam châm và cuộn dây của Einstein.

Chương này dùng sự co độ dài (@eq:tdl-contraction), phép cộng vận tốc (@eq:lrt-add) và quy tắc nhân các hệ số $\gamma$ (@eq:fvc-gamma-product). Từ E1, chương dùng trường của một đường điện tích (@eq:gau-line), trường của một dây dẫn dài (@eq:bsv-wire), lực Lorentz (@eq:mag-lorentz) và tốc độ ánh sáng $c = 1/\sqrt{\mu_0\varepsilon_0}$ (@eq:emw-c).

## Mục tiêu

Sau chương này bạn có thể:

- giải thích lực từ tác dụng lên một điện tích chuyển động gần một dòng điện như một lực điện trong hệ của điện tích, và tính điện tích của dây trong hệ ấy;
- giải thích vì sao một sự trôi chỉ vài phần mười milimét mỗi giây lại cho một lực mà bạn cảm nhận được;
- tính điện trường của một điện tích chuyển động thẳng đều, và mô tả trường ấy dẹt lại thế nào ở tốc độ cao;
- biến đổi điện trường và từ trường qua một phép chuyển hệ;
- tính hai bất biến của trường, và dùng chúng để biết điều gì không phép đổi hệ nào làm được;
- quan sát nam châm và cuộn dây của Einstein trong một bài thực hành, và so sánh các hiệu điện thế với quy tắc của các trường.

## Bạn đã sẵn sàng chưa?

Chương này dùng trường của một đường điện tích và của một dây dẫn từ E1, cùng sự co độ dài và phép cộng vận tốc ở Chương 3 và Chương 4. Hãy thử các câu hỏi sau. Nếu bạn trả lời sai, hãy đọc lại E1, @sec:gau-symmetry và @sec:bsv-biot-savart, hoặc @sec:tdl-length-contraction và @sec:lrt-velocities.

::: check chk:emr-ready
1. Một đường thẳng dài mang điện tích \qty{2.0e-9}{C/m}. Tìm điện trường của nó ở khoảng cách \qty{5.0}{cm}.
2. Một dây dẫn thẳng dài mang dòng \qty{5.0}{A}. Tìm từ trường của nó ở khoảng cách \qty{2.0}{cm}. Một proton đi qua điểm đó với tốc độ \qty{2.0e5}{m/s}, song song với dây. Tìm độ lớn của lực từ tác dụng lên nó.
3. Các hạt cườm nằm cách nhau \qty{1.0}{mm} trên một sợi dây đứng yên. Trong một hệ mà ở đó sợi dây chuyển động dọc theo chiều dài của nó với tốc độ $0{,}6c$, các hạt cách nhau bao xa? Trong hệ đó, mỗi mét có bao nhiêu hạt?
4. Trong hệ $S$, một hạt chuyển động với tốc độ $0{,}8c$ dọc theo trục $x$. Tìm vận tốc của nó trong một hệ chuyển động với tốc độ $0{,}6c$ dọc theo trục $x$.
:::

## Dự đoán

Một dây dẫn dài có dòng điện thì trung hòa, và một điện tích đứng yên cạnh nó không chịu lực nào. Bây giờ hãy cầm điện tích và đi dọc theo dây với đúng tốc độ trôi của các electron, theo chiều chuyển động của chúng. Trong hệ của bạn, các electron đứng yên còn các ion chuyển động. Trước khi đọc tiếp, hãy đoán: điện tích trong tay bạn có chịu lực từ dây không? Nếu có, lực ấy kéo về phía dây hay đẩy ra xa? Hãy ghi lại một dự đoán và một lí do. @sec:emr-wire trả lời câu hỏi này.
