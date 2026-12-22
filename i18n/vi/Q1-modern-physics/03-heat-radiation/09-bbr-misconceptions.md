---
title: Những quan niệm sai
source: content/Q1-modern-physics/03-heat-radiation/09-bbr-misconceptions.md
source_hash: "758466b8"
translator: agent
reviewed_by: ""
---

Sáu ý tưởng sai về bức xạ nhiệt và định luật Planck là phổ biến, trong sách cũng như trên lớp. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:bbr-black-looks-black (Một vật đen trông màu đen)
Một vật đen hấp thụ mọi ánh sáng chiếu vào nó, nhưng nó cũng phát ra ánh sáng, phổ của định luật Planck ở nhiệt độ của nó (@sec:bbr-black-body). Nó chỉ trông màu đen khi nó nguội. Tại $\qty{295}{K}$ đỉnh của $B_\lambda$ ở $\qty{9.8}{\micro m}$, trong vùng hồng ngoại xa, và phần độ trưng giữa $\qty{400}{nm}$ và $\qty{700}{nm}$ là $1{,}3 \times 10^{-23}\ \mathrm{W/m^2}$, mà không mắt nào thấy được. Phần nhìn thấy tăng nhanh theo nhiệt độ, @fig:bbr-misc-glow: $4{,}7 \times 10^{-4}\ \mathrm{W/m^2}$ tại $\qty{800}{K}$, một ánh đỏ mờ trong một căn phòng tối, và $\qty{1.51e5}{W/m^2}$ tại $\qty{2700}{K}$, dây tóc của một bóng đèn. Mặt Trời gần với một vật đen ở $\qty{5772}{K}$, và nó là vật sáng nhất trên bầu trời. Một lỗ nhỏ trên một lò nung là vật đen tốt nhất trong phòng thí nghiệm, và nó sáng như các thành bên trong.
:::

::: figure fig:bbr-misc-glow {fig=q1-03-misc-glow width=1}
Độ trưng của một vật đen giữa $\qty{400}{nm}$ và $\qty{700}{nm}$, bằng $\pi$ nhân tích phân của @eq:bbr-planck-lambda, theo nhiệt độ của nó. Từ $\qty{800}{K}$, nơi ánh sáng bắt đầu thấy được trong bóng tối, đến Mặt Trời, nó tăng theo thừa số $5 \times 10^{10}$. Một bóng đèn ở $\qty{2700}{K}$ phát 5,0 phần trăm độ trưng của nó dưới dạng ánh sáng nhìn thấy, và Mặt Trời 36,6 phần trăm.
:::

::: misconception mis:bbr-peak-body (Đỉnh của một phổ là một tính chất của vật)
Đỉnh phụ thuộc vào biến của đồ thị cũng như vào vật. Một phổ trên một đơn vị bước sóng và một phổ trên một đơn vị tần số khác nhau bởi thừa số $c/\lambda^2$ (@eq:bbr-jacobian), và thừa số này làm dịch đỉnh. Với Mặt Trời, $B_\lambda$ có đỉnh tại $\qty{502}{nm}$, trong vùng lục, còn $B_\nu$ có đỉnh tại ánh sáng $\qty{883}{nm}$, trong vùng hồng ngoại (@fig:bbr-two-peaks, @sec:bbr-stefan-wien). Với bức xạ nền, $B_\lambda$ có đỉnh tại $\qty{1.063}{mm}$ còn $B_\nu$ tại $\qty{160.2}{GHz}$, một bước sóng $\qty{1.87}{mm}$. Cả hai con số đều đúng; chúng trả lời hai câu hỏi khác nhau. Công suất toàn phần, tích phân dưới mỗi đường cong, không phụ thuộc vào biến.
:::

::: misconception mis:bbr-planck-photons (Planck tìm ra photon năm 1900)
Planck gán các bậc $h\nu$ cho năng lượng của các dao động tử trong các thành của một hốc, tức vật chất, chứ không cho ánh sáng (@sec:bbr-planck). Ông xử lí ánh sáng trong hốc bằng lí thuyết Maxwell, như một sóng. Trong nhiều năm ông coi các bậc là một công cụ hình thức và cố suy ra chúng từ vật lí cổ điển [@kragh2000]. Ý tưởng rằng chính ánh sáng đến theo các lượng tử $h\nu$ là của Einstein, năm 1905, và trong nhiều năm Planck không chấp nhận nó. Chương 4 đưa ra bằng chứng cho các lượng tử ánh sáng, hiệu ứng quang điện và sự tán xạ tia X bởi các electron.
:::

::: misconception mis:bbr-uv-catastrophe (Thảm họa tử ngoại đã được đo)
Chưa có phép đo nào cho thấy một bức xạ tăng không giới hạn ở các bước sóng ngắn. "Thảm họa" là một tính chất của định luật Rayleigh-Jeans, định luật cho mọi mode năng lượng $k_\mathrm{B}T$ và do đó một tổng vô hạn (@sec:bbr-modes). Paul Ehrenfest đặt tên cho nó năm 1911 [@ehrenfest1911]. Các phép đo năm 1900 khiến Planck thay đổi định luật của ông ở đầu kia của phổ. Rubens và Kurlbaum thấy tại $\qty{51.2}{\micro m}$, trong vùng hồng ngoại xa, rằng bức xạ tăng tỉ lệ với $T$, trong khi định luật Wien cho một giới hạn (@xp:bbr-rubens-kurlbaum). Ở các bước sóng ngắn, trong vùng nhìn thấy và vùng hồng ngoại gần, các phép đo phù hợp với định luật Wien, và sau đó với định luật Planck.
:::

::: misconception mis:bbr-only-peak (Một vật nóng phát ánh sáng chủ yếu ở bước sóng đỉnh của nó)
Phổ của một vật đen rộng, @fig:bbr-misc-band. Chỉ 13 phần trăm độ trưng nằm trong phạm vi 10 phần trăm quanh $\lambda_\mathrm{max}$. Một phần tư nằm ở các bước sóng dưới đỉnh và ba phần tư ở trên nó, và 28 phần trăm nằm xa hơn $2\lambda_\mathrm{max}$. Hình dạng giống nhau ở mọi nhiệt độ, chỉ bị kéo dài (@sec:bbr-integrals). Đây là lí do một bóng đèn ở $\qty{2700}{K}$, với đỉnh tại $\qty{1.07}{\micro m}$ trong vùng hồng ngoại, vẫn cho ánh sáng nhìn thấy. Đó cũng là lí do Mặt Trời, với đỉnh trong vùng lục, trông màu trắng chứ không màu lục: ánh sáng của nó phủ cả dải nhìn thấy.
:::

::: figure fig:bbr-misc-band {fig=q1-03-misc-band width=1}
Phổ Planck $B_\lambda$ chia cho giá trị đỉnh của nó theo $\lambda/\lambda_\mathrm{max}$, cùng một đường cong ở mọi nhiệt độ. Một phần tư độ trưng ở các bước sóng dưới đỉnh, và 13 phần trăm nằm trong phạm vi 10 phần trăm quanh đỉnh (dải đậm).
:::

::: misconception mis:bbr-cmb-stars (Bức xạ nền là ánh sáng của các ngôi sao xa)
Ánh sáng của các ngôi sao là phổ của nhiều vật ở nhiều nhiệt độ, từ $\qty{3000}{K}$ đến $\qty{30000}{K}$, nhìn qua bụi, và nó không phải là một vật đen. Bức xạ nền khớp với một đường Planck ở $\qty{2.725}{K}$ đến 5 phần 100 000 của đỉnh (@sec:bbr-cmb). Nó cũng như nhau theo mọi hướng đến 1 phần $10^5$, sau khi chuyển động của Trái Đất được loại bỏ, trong khi các ngôi sao nằm trong mặt phẳng của Ngân Hà. Lượng cũng không khớp: bức xạ nền có khoảng 411 photon trong mỗi xentimét khối (@eq:bbr-photon-number), nhiều hơn xa toàn bộ ánh sáng sao trong không gian giữa các thiên hà. Một vật đen cần vật chất và ánh sáng ở trạng thái cân bằng, và vũ trụ sơ khai, nóng và đặc, cho sự cân bằng đó.
:::
