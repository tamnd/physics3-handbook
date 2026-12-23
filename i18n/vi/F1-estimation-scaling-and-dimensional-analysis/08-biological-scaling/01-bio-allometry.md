---
title: Sinh trưởng dị tốc
source: content/F1-estimation-scaling-and-dimensional-analysis/08-biological-scaling/01-bio-allometry.md
source_hash: "5e53f826"
translator: agent:f1
reviewed_by: ""
---

Cua cáy đực vẫy một chiếc càng khổng lồ để tán con cái. Con đực non thì có càng nhỏ, cân xứng với thân nhỏ. Vậy từ lúc nào chiếc càng trở nên khổng lồ? Thật ra nó luôn lớn nhanh hơn phần còn lại của cơ thể. Mục này đo kiểu lớn lên ấy bằng một con số.

## Một luật lũy thừa của sự lớn lên

Năm 1932 Julian Huxley cân 401 con cua cáy đực thuộc loài *Uca pugnax* [@huxley1932]. Ông xếp chúng thành nhóm theo khối lượng $x$ của thân khi bỏ chiếc càng lớn. Với mỗi nhóm ông cho giá trị trung bình của $x$ và khối lượng trung bình $y$ của càng lớn. @fig:bio-crab vẽ 15 nhóm cua non, thân đến khoảng 1 g, trên các trục logarit.

::: figure fig:bio-crab {fig=f1-08-crab width=0.8}
Khối lượng trung bình của càng lớn ở cua cáy đực non theo khối lượng trung bình của phần thân còn lại, trên các trục logarit. Đường màu nhấn là đường khớp bình phương tối thiểu với các logarit. Đường đứt nét có độ dốc 1, ứng với chiếc càng giữ nguyên tỉ phần của nó trong cơ thể.
:::

Các điểm nằm trên một đường thẳng, nên càng cua tuân theo một luật lũy thừa,
$$ y = C x^{\alpha} , $$ {#eq:bio-allometric}
với hằng số $C$ và số mũ $\alpha$. Lấy logarit hai vế: $\log y = \log C + \alpha \log x$. Trên các trục logarit đây là đường thẳng có độ dốc $\alpha$. Khớp bình phương tối thiểu với các logarit cho $\alpha = 1.626 \pm 0.015$, còn Huxley cho 1,62. Khi thân cua non tăng gấp đôi thì càng tăng $2^{1.63} = 3.1$ lần.

Độ dốc ấy nói gì? Nếu càng giữ nguyên tỉ phần trong cơ thể thì nó lớn đúng như thân, với $\alpha = 1$: đó là đường đứt nét. Sự lớn lên với $\alpha \ne 1$ làm đổi hình dạng, và được gọi là **tỉ lệ dị tốc**, hay sinh trưởng dị tốc. Với khối lượng, $\alpha = 1$ là tỉ lệ đẳng cự, trường hợp của Chương 7. Con cua thì dị tốc: càng của nó chiếm phần ngày càng lớn trong cơ thể.

Định luật của Huxley cần thận trọng ở hai đầu. Nó khớp giá trị trung bình của các nhóm chứ không khớp từng con cua, và chỉ đúng trong một giai đoạn sống. Khi thân *Uca pugnax* nặng hơn khoảng 1 g, càng vẫn lớn nhanh hơn thân nhưng với số mũ nhỏ hơn. @exr:bio-crab-phase2 tìm số mũ đó.

## Hai kiểu so sánh

Con cua được so với chính nó khi lớn lên. Phần lớn chương này lại so các con vật trưởng thành thuộc các loài khác nhau, từ chuột chù đến voi. Cùng định luật @eq:bio-allometric mô tả cả hai, chỉ cần thay $x$ bằng khối lượng $m$ của con vật. Số mũ của hai kiểu so sánh không nhất thiết trùng nhau, và dữ liệu của kiểu này không nói gì về kiểu kia.

Theo khối lượng, các số mũ của Chương 7 chia cho ba. Với các con vật cùng hình dạng, một độ dài tăng theo $m^{1/3}$ còn một diện tích tăng theo $m^{2/3}$. Số mũ đo được mà khác các giá trị này thì cho thấy hình dạng đổi theo kích thước ra sao.

## Xương của các con vật lớn

Galileo lập luận rằng con vật lớn cần xương dày hơn so với chiều dài, và Chương 7 đã tìm ra quy tắc cho cùng một ứng suất, $d \propto L^{3/2}$. Động vật thật có theo quy tắc ấy không? Năm 1979 Alexander cùng ba đồng nghiệp đo xương chân của 37 loài thú, từ chuột chù đến voi [@alexander1979]. Xét chung tất cả, chiều dài tăng khoảng theo $m^{0.35}$, còn đường kính theo $m^{0.36}$.

Các số mũ này gần với $1/3$ của một hình dạng. Vậy xương thú giữ gần như cùng một hình dạng trên một khoảng kích thước rất rộng. @fig:bio-bones cho thấy điều đó nghĩa là gì với một con vật nặng gấp một triệu lần một con vật nhỏ. Mọi xương được vẽ cùng chiều dài, nên chỉ thấy độ dày so với chiều dài.

::: figure fig:bio-bones {fig=f1-08-bones width=1}
Một xương chân của con vật nhỏ và ba xương của con vật nặng gấp một triệu lần, tất cả vẽ cùng một chiều dài. Xương đo được có các số mũ của Alexander và các đồng nghiệp. Đồng dạng đàn hồi là mô hình ở @sec:bio-models. Xương có cùng ứng suất theo quy tắc của Galileo.
:::

Xương có cùng ứng suất sẽ dày hơn 10 lần so với chiều dài, còn xương thật chỉ dày hơn 15 %. Thế nên con vật lớn phải giữ xương khỏi gãy theo cách khác, mà Chương 7 đã nêu: chúng đứng và chạy với chân thẳng hơn, nhờ đó cơ và xương chịu lực nhỏ hơn. Hình dạng xương hầu như không đổi, còn tư thế thì đổi.

Phép khớp che đi sự khác nhau giữa các nhóm động vật. Trong họ Trâu bò (Bovidae), gồm trâu bò và linh dương, số mũ của chiều dài gần 1/4 hơn nhiều, đúng giá trị của đồng dạng đàn hồi [@alexander1979]. Một số mũ chung cho mọi loài thú là trung bình của các nhóm như thế.

::: check chk:bio-allometry
1. Một chiếc càng lớn theo $y \propto x^{1.6}$. Thân tăng 3 lần thì càng tăng bao nhiêu lần?
2. Một bộ phận của con vật đang lớn có khối lượng tăng theo $m^{0.5}$, với $m$ là khối lượng con vật. Đây là sự lớn lên đẳng cự hay dị tốc? Bộ phận ấy chiếm phần lớn hơn hay nhỏ hơn trong cơ thể?
3. Chiều dài một xương tăng theo $m^{0.35}$ và đường kính theo $m^{0.36}$. Với con vật nặng gấp 1000 lần, tỉ số đường kính trên chiều dài đổi bao nhiêu lần?
:::
