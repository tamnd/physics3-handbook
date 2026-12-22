---
title: Vì sao là 3/4?
source: content/F1-estimation-scaling-and-dimensional-analysis/08-biological-scaling/03-bio-models.md
source_hash: "504a4071"
translator: agent:f1
reviewed_by: ""
---

Định luật bề mặt cho một lí do nhưng sai số mũ. Định luật Kleiber cho số mũ tốt hơn mà không có lí do. Nhà vật lí thì muốn cả hai. Mục này xét ba mô hình (@fig:bio-models), mỗi mô hình với các giả thiết riêng, và đem từng mô hình đối chiếu với dữ liệu.

::: figure fig:bio-models {fig=f1-08-models width=1}
Ba mô hình của mục này. Trái: nhiệt thoát ra qua bề mặt. Giữa: một cột và một cột cao gấp bốn lần, uốn cong như nhau dưới trọng lượng của chính chúng. Phải: một mạng ống phân nhánh, tận cùng bằng các đơn vị nhỏ cùng một cỡ.
:::

## Nhiệt thoát qua bề mặt

Mô hình đầu tiên là của Rubner. Nó giả thiết con vật tạo ra đúng lượng nhiệt thoát qua da. Nó cũng giả thiết mọi con vật cùng một hình dạng, với da ấm như nhau và được che phủ như nhau. Khi đó công suất tăng theo bề mặt, tức theo $m^{2/3}$.

Mô hình hợp nhất với các con vật nhỏ, ở đó nhiệt mất đi chiếm phần lớn ngân sách năng lượng. Các loài thú dưới 10 kg quả thật cho số mũ gần 2/3 (@sec:bio-kleiber). Nhưng trên toàn khoảng khối lượng thì số mũ lớn hơn. Mô hình cũng dựa nặng vào các điều kiện của nó. Các con vật khác nhau về lông, mỡ và độ ấm của da, nên mỗi mét vuông không mất cùng một nhiệt lượng. Hơn nữa, con vật nghỉ trong không khí ấm vẫn tạo nhiệt dù không cần đến. Vậy bề mặt quyết định cơ thể ấm cần bao nhiêu nhiệt khi trời lạnh. Nó không giải thích vì sao các tế bào dùng đúng công suất mà chúng dùng.

## Đồng dạng đàn hồi

Năm 1973 Thomas McMahon nhìn cơ thể động vật như các cột và các dầm [@mcmahon1973]. Cột cao và mảnh thì bị uốn hay oằn dưới chính trọng lượng của nó. McMahon giả thiết rằng chân và thân của động vật mọi cỡ đều uốn đi cùng một phần chiều dài. Với cột dài $l$ và đường kính $d$, điều này đòi hỏi
$$ l \propto d^{2/3} . $$ {#eq:bio-elastic}
Đây là sự đồng dạng đàn hồi theo nghĩa của McMahon. Khối lượng tăng theo $l d^{2}$, tức theo $d^{8/3}$. Thế thì $d \propto m^{3/8}$, và tiết diện của chân tăng theo $d^{2} \propto m^{3/4}$.

Hệ thức này chính là quy tắc $d \propto L^{3/2}$ của Galileo ở Chương 7, nhưng hai mô hình khác nhau ở khối lượng. Con vật của Galileo giữ nguyên hình dạng cơ thể, nên $m \propto L^{3}$ và $d/L \propto m^{1/6}$. Ở con vật của McMahon thì thân và chân cùng to ra, nên $m \propto l d^{2}$ và $d/l \propto m^{1/8}$. Khi khối lượng gấp một triệu lần, tỉ số đường kính trên chiều dài của xương tăng 10 lần theo mô hình đầu và 5,6 lần theo mô hình sau (@fig:bio-bones).

Giả thiết thứ hai nối hình dạng với công suất. Lực của cơ tăng theo tiết diện của nó, và McMahon cho rằng công suất của cơ cũng tăng theo tiết diện. Vậy công suất tăng theo $m^{3/4}$. Mô hình còn dự đoán các thời gian, chẳng hạn chu kì của một bước chân, tăng theo $m^{1/4}$.

Mô hình đứng vững đến đâu? Xương của phần lớn các loài thú dài ra khoảng theo $m^{0.35}$, chứ không theo $m^{1/4}$ của mô hình (@sec:bio-allometry). Chỉ trâu bò và linh dương là gần với nó. Vậy hình dạng mà mô hình giả thiết không phải hình dạng của phần lớn các loài thú, dù công suất của chúng theo gần đúng $m^{3/4}$. Mà tốc độ cơ bản chủ yếu là công suất của các cơ quan bên trong lúc nghỉ, chứ không phải của cơ.

## Các mạng phân nhánh

Năm 1997 Geoffrey West, James Brown và Brian Enquist dựng một mô hình dựa trên mạng dẫn máu [@west1997]. Máu mang tới ôxi mà mỗi tế bào đốt, nên công suất không thể vượt quá lượng mà mạng cung cấp. Mô hình có ba giả thiết:

1. Mạng phân nhánh khắp cơ thể và lấp đầy không gian: mỗi ống nhỏ nhất nuôi một vùng tế bào nhỏ quanh nó.
2. Các ống nhỏ nhất, tức mao mạch, giống nhau ở chuột và ở cá voi, và mỗi mao mạch dẫn cùng một lưu lượng.
3. Mạng tốn ít năng lượng nhất có thể để bơm máu.

Xét một mạng mà ở mỗi cấp $k$ mỗi ống tách thành $n$ ống (@fig:bio-network). Mỗi ống ở cấp $k + 1$ có bán kính $r_{k+1} = \beta r_k$ và chiều dài $l_{k+1} = \gamma l_k$.

::: figure fig:bio-network {fig=f1-08-network width=0.8 interactive=bio-network}
Một mạng ống mà ở mỗi cấp mỗi ống tách làm hai. Bán kính và chiều dài nhỏ đi theo các hệ số cố định từ cấp này sang cấp sau. Chỉ vẽ vài cấp đầu.
:::

Các giả thiết xác định $\beta$ và $\gamma$. Mạng lấp đầy không gian thì mỗi ống nuôi một vùng có cỡ chừng $l_k$ quanh nó. $n^{k}$ ống ở cấp $k$ lấp cùng một thể tích ở mọi cấp, nên $n^{k} l_k^{3}$ như nhau với mọi $k$, và $\gamma = n^{-1/3}$. Ở các động mạch lớn, muốn tốn ít năng lượng nhất thì tổng tiết diện phải giữ nguyên tại mỗi chỗ phân nhánh. Nếu không, xung của tim sẽ phản xạ ở mỗi chỗ phân nhánh. Vậy $n r_{k+1}^{2} = r_k^{2}$, và $\beta = n^{-1/2}$.

Bây giờ hãy đếm máu. Các ống ở cấp $k$ chứa thể tích $n^{k} \pi r_k^{2} l_k$. Từ cấp này sang cấp sau, thể tích ấy đổi theo hệ số $n \beta^{2} \gamma = n^{-1/3}$, nên các ống lớn nhất chứa nhiều máu nhất. Các cấp được đếm từ $k = 0$, ống lớn nhất, tới $k = N$, các mao mạch. Vậy có $N_\mathrm{c} = n^{N}$ mao mạch, và bán kính, chiều dài của ống lớn nhất là $r_0 = r_N \beta^{-N}$ và $l_0 = l_N \gamma^{-N}$. Thể tích của ống lớn nhất khi đó là $\pi r_N^{2} l_N\, n^{N} n^{N/3}$. Tổng theo mọi cấp là một bội cố định của nó, nên thể tích máu là
$$ V_\mathrm{b} \propto N_\mathrm{c}^{4/3} . $$ {#eq:bio-network}
Mô hình lấy thể tích máu tăng theo khối lượng, đúng như ở thú [@west1997]. Vậy $N_\mathrm{c} \propto m^{3/4}$. Mỗi mao mạch dẫn cùng một dòng ôxi, nên công suất tăng theo $N_\mathrm{c}$, tức theo $m^{3/4}$. @exr:bio-network-volume kiểm tra phép tính tổng này.

## Những gì còn bỏ ngỏ

Mỗi mô hình chỉ ra được 3/4 nhờ các giả thiết của nó, mà giả thiết nào cũng kiểm tra được. Mô hình mạng giải thích được nhiều hơn công suất. Nó còn dự đoán bán kính động mạch chủ và nhịp tim đổi theo khối lượng ra sao [@west1997]. Đó là thế mạnh của nó. Nhưng mạng thật không phân nhánh theo các bước đều nhau. Và mô hình chỉ giữ tổng tiết diện ở các động mạch lớn. Trong các ống nhỏ, nơi máu chảy êm, bán kính nhỏ đi theo một hệ số khác [@west1997].

Dữ liệu thêm vào hai vấn đề. Thứ nhất, số mũ khớp được của thú là khoảng 0,71 chứ không phải 0,75, và khoảng tin cậy 95 % của một số nghiên cứu loại 3/4 (@fig:bio-exponents). Thứ hai, đồ thị log-log bị cong, nên một số mũ duy nhất chỉ là trung bình trên một khoảng khối lượng [@kolokotrones2010]. Dodds, Rothman và Weitz thấy rằng dữ liệu của các loài thú nhỏ không loại được 2/3. Họ cũng thấy các lập luận cho 3/4 cần những giả thiết chưa được kiểm tra [@dodds2001]. Đến năm 2026 vẫn chưa có mô hình nào được mọi nhà sinh học chấp nhận.

::: check chk:bio-models
1. Theo sự đồng dạng đàn hồi, $l \propto d^{2/3}$. Một con vật có khối lượng gấp 16 lần con kia. Chân nó dài hơn và dày hơn bao nhiêu lần?
2. Một mạng tách mỗi ống thành $n = 4$ ống. Tìm $\beta$ và $\gamma$.
3. Giả thiết nào của mô hình mạng cố định cỡ của mao mạch? Điều gì sẽ đổi nếu các con vật lớn có mao mạch lớn hơn?
:::
