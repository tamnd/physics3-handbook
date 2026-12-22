---
title: "Bài tập"
source: content/F1-estimation-scaling-and-dimensional-analysis/07-scaling-laws/exercises.md
source_hash: "62f32067"
translator: agent:f1
reviewed_by: ""
---

## Diện tích, thể tích và độ bền

::: exercise exr:scl-flour {level=2 kind=computation}
Bột mì gồm những hạt nhỏ (@fig:scl-exr-flour). (a) Hãy chứng tỏ rằng $N$ quả cầu bằng nhau có đường kính $d$ và khối lượng riêng $\rho$, với tổng khối lượng $M$, có tổng diện tích $6M/(\rho d)$. (b) Hãy tìm diện tích của các hạt trong 1,0 kg bột mì, với $d = \qty{50}{\micro m}$ và $\rho = \qty{1500}{kg/m^3}$. (c) Hãy so sánh nó với diện tích của một khối lập phương có cùng khối lượng và cùng khối lượng riêng. (d) Một bao bột mì cháy chậm, nhưng một đám mây bụi bột mì trong không khí có thể nổ. Vì sao?
:::

::: figure fig:scl-exr-flour {fig=f1-07-exr-flour width=1}
Một khối lập phương bột mì và cùng khối lượng đó dưới dạng các hạt nhỏ, cho @exr:scl-flour. Không theo tỉ lệ.
:::

::: exercise exr:scl-bone-shape {level=2 kind=derivation}
Các động vật có kích thước khác nhau mang trọng lượng của chúng trên các xương chân có cùng ứng suất. Khối lượng tăng theo $L^{3}$, và chiều dài của một xương tăng theo $L$. (a) Hãy chứng tỏ rằng đường kính của một xương chia cho chiều dài của nó tăng theo $L^{1/2}$. (b) Một động vật dài gấp 16 lần một động vật khác. Xương của nó dày hơn bao nhiêu lần so với chiều dài của nó? (c) Các loài thú thật, trên một khoảng kích thước rộng, có xương chỉ dày hơn một chút so với chiều dài của chúng. Hãy dùng @sec:scl-strength để nói chúng mang trọng lượng của mình như thế nào.
:::

::: exercise exr:scl-column {level=1 kind=computation}
Một tháp gạch có cùng tiết diện ở mọi độ cao (@fig:scl-exr-column). Gạch và vữa vỡ ở ứng suất 20 MPa, và khối lượng riêng của tường là $\qty{1900}{kg/m^3}$. (a) Hãy tìm độ cao mà ở đó chân tường bị nghiền vỡ. (b) Các tháp gạch cao nhất thấp hơn giá trị này nhiều. Hãy nêu hai lí do.
:::

::: figure fig:scl-exr-column {fig=f1-07-exr-column width=1}
Một tháp gạch có một tiết diện, và trọng lượng mà lớp dưới cùng mang, cho @exr:scl-column.
:::

::: exercise exr:scl-women-records {level=2 kind=data}
Hãy dùng tập dữ liệu `iwf-records`. (a) Hãy tìm số mũ của định luật cho các kỉ lục của nữ chỉ từ hai hạng cân 49 kg và 81 kg. (b) Hãy so sánh nó với đường khớp của @sec:scl-strength và với $\frac{2}{3}$. (c) Hãy dự đoán tổng cử của hạng cân 87 kg từ kỉ lục của hạng cân 81 kg, với số mũ của bạn và với $\frac{2}{3}$. Hãy dự đoán nó cả từ đường khớp. Hãy so sánh ba giá trị với mức mà IWF đặt ra, 294 kg.
:::

::: exercise exr:scl-per-kg {level=1 kind=computation}
Hãy dùng các kỉ lục của nam ở các hạng cân 55 kg và 109 kg trong `iwf-records`. (a) Hãy tìm tổng cử cho mỗi kilôgam của giới hạn của mỗi hạng cân. (b) Hãy tìm tỉ số của hai giá trị. (c) Hãy so sánh nó với tỉ số mà định luật $\frac{2}{3}$ dự đoán.
:::

::: exercise exr:scl-centrifuge {level=2 kind=context}
Các kĩ sư thử nghiệm một mô hình của một con đập đất, nhỏ hơn con đập 50 lần theo mỗi chiều dài, trong một máy li tâm lớn (@fig:scl-exr-centrifuge). Mô hình nằm ở bán kính 4,0 m. Hãy lấy bán kính đến giữa mô hình. (a) Máy li tâm phải cho gia tốc nào để mô hình có cùng ứng suất như con đập? (b) Hãy tìm tốc độ quay theo vòng trên phút. (c) Con đập cao 30 m, và đất có $\rho = \qty{1900}{kg/m^3}$. Hãy tìm ứng suất ở đáy của con đập và của mô hình.
:::

::: figure fig:scl-exr-centrifuge {fig=f1-07-exr-centrifuge width=1}
Một máy li tâm nhìn từ trên xuống, với một mô hình của một con đập trong giỏ của nó, cho @exr:scl-centrifuge.
:::

## Nhiệt và nhảy

::: exercise exr:scl-baby {level=2 kind=estimation}
Một em bé 3,5 kg và một người lớn 70 kg có hình dạng gần giống nhau. (a) Theo @eq:scl-heat-per-kg, em bé phải tạo ra nhiều nhiệt hơn cho mỗi kilôgam bao nhiêu lần, ở cùng nhiệt độ của da và của không khí? (b) Hãy nêu một lí do khiến hình dạng của một em bé làm thừa số này còn lớn hơn nữa. (c) Vì sao cha mẹ đội mũ cho một em bé sơ sinh?
:::

::: exercise exr:scl-ham {level=2 kind=computation}
Một cái giăm bông 2,0 kg cần 2,0 h trong nước sôi liu riu. Một cái giăm bông 4,0 kg có cùng hình dạng. (a) Hãy dùng @eq:scl-cooling để dự đoán thời gian của nó. (b) Một số sách nấu ăn cho một thời gian cho mỗi kilôgam. Quy tắc đó sẽ cho thời gian nào? (c) Quy tắc nào nấu cái giăm bông lớn hơn quá lâu, và lâu hơn bao nhiêu? (d) Trong một lò nướng, tỉ số của hai thời gian sẽ lớn hơn hay nhỏ hơn trong (a)?
:::

::: exercise exr:scl-takeoff {level=1 kind=computation}
Một con châu chấu rời mặt đất với tốc độ 3,2 m/s, như trong @sec:scl-jumping. Hai chân sau của nó đẩy trên một đoạn 40 mm. (a) Hãy dùng @eq:scl-push để tìm thời gian đẩy. (b) Bennet-Clark đo được một lần đẩy kéo dài 25 ms đến 30 ms [@bennetclark1975]. Hãy so sánh. (c) Hãy tìm gia tốc trung bình trong lần đẩy, tính theo bội số của $g$.
:::

::: exercise exr:scl-drag-jump {level=3 kind=derivation}
Hãy coi một động vật biết nhảy là một khối lập phương cạnh $L$ có khối lượng riêng của nước, $\qty{1000}{kg/m^3}$. Lực cản của không khí là $F = \frac{1}{2}\rho_\text{a} C_\mathrm{D} v^{2} L^{2}$, với $\rho_\text{a} = \qty{1.2}{kg/m^3}$ và $C_\mathrm{D} = 1$. (a) Hãy tìm lực cản chia cho trọng lượng ở tốc độ cất cánh $v$, dưới dạng một công thức. (b) Hãy tính nó cho một con bọ chét với $L = \qty{1.0}{mm}$ ở 1,0 m/s và cho một người với $L = \qty{0.41}{m}$ ở 3,1 m/s. (c) Ở 3,0 m/s, với cạnh $L$ nhỏ hơn giá trị nào thì lực cản lúc cất cánh lớn hơn trọng lượng?
:::

## Tần số và bài thực hành

::: exercise exr:scl-tuning-fork {level=1 kind=computation}
Một âm thoa có các nhánh dài 80 mm và phát âm ở 440 Hz (@fig:scl-exr-fork). Một người làm âm thoa muốn có một âm thoa cùng loại thép và cùng độ dày ở 523,25 Hz. Mỗi nhánh là một thanh bị giữ ở một đầu. Các nhánh phải dài bao nhiêu?
:::

::: figure fig:scl-exr-fork {fig=f1-07-exr-fork width=1}
Hai âm thoa có cùng độ dày với các nhánh có chiều dài khác nhau, cho @exr:scl-tuning-fork.
:::

::: exercise exr:scl-bass {level=2 kind=context}
Dây buông cao nhất của một cây vĩ cầm, dây G, dao động trên một đoạn 0,33 m ở 196 Hz. Dây G của một cây đàn contrabass dao động trên một đoạn 1,05 m ở 98 Hz, thấp hơn một quãng tám. (a) Hãy dự đoán tần số của dây đàn contrabass từ dây vĩ cầm theo $f \propto 1/L$, với cùng $F_\mathrm{T}/\mu$. (b) $F_\mathrm{T}/\mu$ của dây đàn contrabass phải lớn hơn của dây vĩ cầm bao nhiêu lần? (c) Một dây cùng loại với dây vĩ cầm, với cùng $F_\mathrm{T}/\mu$, phải dài bao nhiêu để có 98 Hz?
:::

::: exercise exr:scl-ruler-thickness {level=2 kind=data}
Đường khớp của $1/\sqrt{\bar f}$ theo $L$ trong @lab:scl-singing-ruler có hệ số góc $\qty{1.236}{s^{1/2}/m}$, và nó cho $\delta = \qty{4.3}{mm}$. (a) Hãy tìm $C$ trong $f = C/(L + \delta)^{2}$. (b) Hãy dùng @eq:scl-beam với thép của @ex:scl-ruler-half để tìm độ dày của cây thước. (c) Hãy dự đoán tần số ở chiều dài tự do 15 cm, có và không có $\delta$.
:::

::: exercise exr:scl-legs-program {level=3 kind=computation}
Hãy viết một chương trình ngắn để phóng to một người 70 kg và cao 1,75 m theo hệ số $\lambda$, với các bước 1 %. Xương đùi có tiết diện $\qty{4.0}{cm^2}$ của @ex:scl-giant (@fig:scl-exr-legs). Khi chạy, một chân mang 3 lần trọng lượng, và xương gãy ở 170 MPa. Hãy coi đây là các giá trị thô, và coi xương là một cột không bị uốn. (a) Với mỗi $\lambda$, hãy tìm ứng suất trong xương khi chạy, và tìm $\lambda$ đầu tiên mà ở đó xương gãy. Hãy cho chiều cao và khối lượng ở $\lambda$ đó. (b) Hãy sửa chương trình để đường kính của xương tăng theo $L^{5/4}$. Bây giờ xương gãy ở đâu? (c) Hãy kiểm tra cả hai đáp số bằng tay. (d) Hệ số an toàn từ 2 đến 4 của Biewener trong @sec:scl-strength cho một $\lambda$ nhỏ hơn nhiều. Vì sao?
:::

::: figure fig:scl-exr-legs {fig=f1-07-exr-legs width=1}
Xương đùi như một cột mang lực của một chân khi chạy, cho @exr:scl-legs-program.
:::
