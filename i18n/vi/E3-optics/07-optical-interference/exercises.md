---
title: Bài tập
source: content/E3-optics/07-optical-interference/exercises.md
source_hash: "b95958e8"
translator: agent
reviewed_by: ""
---

## Hai chùm sáng

::: exercise exr:ifr-visibility {level=1 kind=computation}
Hai chùm sáng từ cùng một nguồn gặp nhau với $I_2 = I_1/9$. (a) Tìm độ rõ của các vân và tỉ số $I_\mathrm{max}/I_\mathrm{min}$. (b) Tỉ số $I_2/I_1$ nào cho các vân có $\mathcal{V} = 0{,}5$?
:::

::: exercise exr:ifr-max-visibility {level=2 kind=derivation}
(a) Từ @eq:ifr-visibility, chứng tỏ rằng $\mathcal{V} \le 1$ với hai chùm bất kì, và $\mathcal{V} = 1$ chỉ khi $I_1 = I_2$. (b) Chứng tỏ rằng trung bình của @eq:ifr-two-beam trong trọn một vòng của $\delta$ là $I_1 + I_2$. Giải thích vì sao điều này nghĩa là vân tối không phá hủy ánh sáng.
:::

::: exercise exr:ifr-crossed {level=2 kind=derivation}
Trường của hai chùm sáng cùng tần số nằm dọc theo hai đường thẳng hợp với nhau góc $\psi$. (a) Độ rọi năng lượng tỉ lệ với trung bình của $\lvert\mathbf{E}_1 + \mathbf{E}_2\rvert^2$. Chứng tỏ rằng $I = I_1 + I_2 + 2\sqrt{I_1I_2}\cos\psi\cos\delta$. (b) Chứng tỏ rằng các trường vuông góc nhau, với $\psi = 90^\circ$, không cho vân. (c) Tìm độ rõ của vân với hai chùm bằng nhau có $\psi = 60^\circ$.
:::

::: exercise exr:ifr-coherence {level=2 kind=computation}
(a) Kính lọc cho qua ánh sáng của ngọn đèn từ 545 tới \qty{555}{nm}. Dùng @eq:ifr-coherence-length để tìm độ dài kết hợp. (b) Trong ánh sáng này, bạn có thể thấy khoảng bao nhiêu vân của hai khe Young, và trong ánh sáng trắng là bao nhiêu? (c) Giả sử laser \qty{632.8}{nm} có độ trải bước sóng chỉ \qty{0.002}{nm}. Tìm độ dài kết hợp của laser.
:::

## Khe và gương

::: exercise exr:ifr-young-measure {level=1 kind=computation}
Một sinh viên chiếu bút laser lên hai khe cách nhau \qty{0.70}{mm}. Trên bức tường cách \qty{3.00}{m}, cô đánh dấu tâm của 11 vân sáng liên tiếp. Dấu đầu và dấu cuối cách nhau \qty{27.0}{mm}. Tìm bước sóng của laser.
:::

::: exercise exr:ifr-young-shift {level=2 kind=context}
Xét các khe và laser ở @ex:ifr-young-slits. (a) Toàn bộ dụng cụ được đặt vào nước có $n = 1{,}333$. Tìm khoảng vân mới, và giải thích sự thay đổi. (b) Trở lại không khí, một tấm thủy tinh dày \qty{10}{\micro m} có $n = 1{,}52$ che một khe. Tìm xem hình ảnh vân dịch đi bao nhiêu vân, và theo hướng nào. Ánh sáng có còn đủ kết hợp không? Dùng độ dài kết hợp của laser ở @sec:ifr-two-beams.
:::

::: exercise exr:ifr-cliff {level=3 kind=context}
Kính thiên văn vô tuyến đặt trên vách đá cao $h = \qty{80}{m}$ so với mặt biển lặng (@fig:ifr-exr-cliff). Kính thu sóng có $\lambda = \qty{1.50}{m}$ từ một nguồn đang mọc lên trên đường chân trời. Mỗi sóng tới chảo ăng-ten trực tiếp và cả qua phản xạ trên mặt biển, nơi $r = -1$ khi tới gần như sát mặt. (a) Chứng tỏ rằng hiệu đường đi là $2h\sin\theta$ với nguồn ở xa có góc ngẩng $\theta$. (b) Tìm tín hiệu ở đường chân trời, và góc ngẩng của cực đại thứ nhất. (c) Tìm độ thay đổi góc ngẩng từ cực đại này sang cực đại kế tiếp. So sánh vách đá với gương Lloyd.

::: figure fig:ifr-exr-cliff {fig=e3-07-exr-cliff width=0.75}
Chảo ăng-ten vô tuyến trên vách đá cao $h$ so với mặt biển. Sóng từ nguồn ở xa có góc ngẩng $\theta$ tới chảo trực tiếp và sau khi phản xạ trên mặt biển.
:::
:::

## Màng mỏng

::: exercise exr:ifr-soap-400 {level=1 kind=computation}
Màng xà phòng có $n = 1{,}333$ dày \qty{400}{nm}, và ánh sáng trắng chiếu lên màng dọc theo pháp tuyến. (a) Màng phản xạ mạnh nhất những bước sóng nhìn thấy nào? (b) Màng hoàn toàn không phản xạ bước sóng nhìn thấy nào? (c) Cho biết màng trông có màu gì, và so sánh với @ex:ifr-soap-300.
:::

::: exercise exr:ifr-oil {level=2 kind=computation}
Lớp dầu có $n = 1{,}47$ nằm trên nước. Nhìn dọc theo pháp tuyến, một điểm của lớp dầu phản xạ mạnh 630 và \qty{450}{nm}, và không phản xạ mạnh bước sóng nào ở giữa hai giá trị đó. (a) Tìm độ dày của lớp dầu tại điểm đó. (b) Giờ bạn nhìn cùng điểm đó dưới góc $30^\circ$ so với pháp tuyến. Tìm hai bước sóng phản xạ mạnh, và cho biết các màu thay đổi thế nào khi bạn nghiêng đầu.
:::

::: exercise exr:ifr-hair {level=2 kind=computation}
Hai lam kính hiển vi dài \qty{75.0}{mm} chạm nhau ở một đầu, và sợi tóc nằm giữa chúng ở đầu kia (@fig:ifr-exr-hair). Trong ánh sáng vàng của đèn natri, \qty{589}{nm}, bạn đếm được 41 vân tối dọc theo lam kính. Vân đầu cách vân cuối \qty{10.0}{mm}. (a) Tìm góc của nêm. (b) Tìm độ dày của sợi tóc. (c) Hình ảnh vân thay đổi thế nào nếu nước lấp đầy nêm?

::: figure fig:ifr-exr-hair {fig=e3-07-exr-hair width=0.75}
Nêm không khí giữa hai lam kính hiển vi, được sợi tóc giữ cách nhau ở một đầu. Nhìn từ trên xuống trong ánh sáng natri, nêm cho thấy các vân tối thẳng.
:::
:::

::: exercise exr:ifr-newton-water {level=2 kind=context}
Trong quan sát thứ mười, Newton để nước thấm vào giữa các tấm kính của ông. Ông thấy đường kính của các vân tròn giảm theo tỉ số khoảng bảy trên tám [@newton1704]. Độ dày của khe hở ở mỗi vân tròn giảm theo tỉ số khoảng ba trên bốn. (a) Chứng tỏ rằng chất lỏng có chiết suất $n$ trong khe hở cho các vân tròn tối ở $r_m = \sqrt{m\lambda R/n}$. (b) Tìm hai tỉ số với nước có $n = 1{,}333$, và so sánh với tỉ số của Newton. (c) Tìm bán kính của vân tròn tối thứ mười ở @ex:ifr-newton khi có nước trong khe hở.
:::

::: exercise exr:ifr-coating-design {level=3 kind=derivation}
Lớp có chiết suất $n_\mathrm{c}$ nằm trên thủy tinh có chiết suất $n_\mathrm{g}$. Tính cả mọi lần nảy bên trong lớp, trường phản xạ khi tới vuông góc là $r = (r_1 + r_2e^{-iD})/(1 + r_1r_2e^{-iD})$, với $D = 4\pi n_\mathrm{c}d/\lambda$. (a) Chứng tỏ rằng lớp một phần tư bước sóng cho @eq:ifr-coating-r. (b) Chỉ giữ hai chùm ở @fig:ifr-film-rays (c), sao cho $r \approx r_1 - r_2$ với lớp một phần tư bước sóng. Tìm $R$ với MgF₂ trên N-BK7 ở \qty{550}{nm}, và so sánh với @ex:ifr-coating. (c) Một lớp MgF₂ duy nhất hợp nhất với loại thủy tinh nào?
:::
