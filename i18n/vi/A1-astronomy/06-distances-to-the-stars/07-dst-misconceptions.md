---
title: Những quan niệm sai về khoảng cách của các ngôi sao
source: content/A1-astronomy/06-distances-to-the-stars/07-dst-misconceptions.md
source_hash: "dd6ec7a7"
translator: agent:m1ch12
reviewed_by: ""
---

Khoảng cách của các ngôi sao nằm xa ngoài đời sống hằng ngày, và những ý tưởng sai về chúng rất phổ biến. Mỗi khung dưới đây nêu một ý tưởng, nói vì sao nó sai và chỉ đến mục giải quyết nó.

::: misconception mis:dst-same-distance (Mọi ngôi sao ở cùng một khoảng cách)
"Các ngôi sao nằm trên một vòm, tất cả ở cùng một khoảng cách." Bầu trời trông như một vòm vì mắt không thể đánh giá khoảng cách của một điểm sáng. Các thị sai nói khác. Proxima Centauri cách $\qty{1.30}{pc}$ và sao Thiên Lang cách $\qty{2.64}{pc}$ [@reyle2021], trong khi Deneb cách khoảng $\qty{430}{pc}$ [@vanleeuwen2007]. Ngay cả các sao của chòm Lạp Hộ cũng nằm giữa 77 và 714 pc, @fig:dst-mis-constellations. Thị sai ở @sec:dst-parallax đo từng khoảng cách một cách riêng rẽ.
:::

::: misconception mis:dst-light-year-time (Năm ánh sáng là một khoảng thời gian)
"Một năm ánh sáng là một thời gian dài." Nó là một khoảng cách: quãng đường ánh sáng đi trong một năm 365,25 ngày. Tức là $\const[4]{c} \times 365{,}25 \times \qty{86400}{s} = \qty{9.461e15}{m}$, và một parsec bằng 3,26 năm ánh sáng. Proxima Centauri cách 4,25 năm ánh sáng, nên ánh sáng của nó rời nó 4,25 năm trước khi đến chúng ta. Thời gian là hệ quả của khoảng cách, không phải nghĩa của từ này, @sec:dst-parsec.
:::

::: misconception mis:dst-parallax-visible (Có thể thấy thị sai bằng mắt)
"Với mắt tinh và sự kiên nhẫn, bạn có thể thấy các sao gần dịch chuyển trong năm." Thị sai lớn nhất của mọi ngôi sao, của Proxima Centauri, là $\qty{0.768}{″}$ [@reyle2021]. Mắt tách được hai điểm cách nhau khoảng $\qty{60}{″}$ (@sec:tel-resolution), lớn hơn 78 lần. Ngay cả toàn bộ dao động trong năm, gấp đôi thị sai, cũng nhỏ hơn 39 lần mức cần. Mọi thị sai đều nhỏ hơn độ nhòe do không khí, khoảng $\qty{1}{″}$ (@sec:tel-resolution). Ngay cả với kính thiên văn, thị sai đầu tiên chỉ đến vào năm 1838 [@fraknoi2022, Section 19.2], @sec:dst-parallax.
:::

::: misconception mis:dst-error-distance (Sai số thị sai lớn hơn nghĩa là sao xa hơn)
"Một ngôi sao có thị sai với sai số gấp đôi thì ở xa gấp đôi." Sai số của một thị sai đến từ dụng cụ và ánh sáng của ngôi sao, không phải từ khoảng cách. Trong danh mục Hipparcos, Mizar có sai số $\qty{0.00171}{″}$ ở 26 pc, và Antares có $\qty{0.00100}{″}$ ở 170 pc [@vanleeuwen2007]. Mizar có sai số lớn hơn nhưng gần hơn 6,5 lần. Điều tăng theo khoảng cách là sai số tương đối $\sigma_\varpi/\varpi$: 4,5 phần trăm với Mizar và 17 phần trăm với Antares, @sec:dst-gaia.
:::

::: misconception mis:dst-bright-near (Sao sáng thì gần và sao mờ thì xa)
"Các ngôi sao sáng nhất trên bầu trời là gần nhất, còn các sao mờ thì ở xa." Cấp sao biểu kiến trộn lẫn ánh sáng của một ngôi sao với khoảng cách của nó, @eq:dst-distance-modulus. Proxima Centauri, ngôi sao gần nhất, có $m_V = 11{,}13$ và cần một kính thiên văn [@reyle2021]. Deneb, xa hơn Proxima hơn 300 lần, có $m_V = 1{,}25$ [@esa1997]. Sáu trong 22 ngôi sao sáng nhất nằm xa hơn 100 pc, @fig:dst-absolute-apparent và @sec:dst-luminosity.
:::

::: misconception mis:dst-constellations (Một chòm sao là một nhóm sao)
"Các sao của một chòm sao ở gần nhau trong không gian." Một chòm sao là một hình mẫu của các hướng, nhìn từ một chỗ. Ba ngôi sao của thắt lưng chòm Lạp Hộ trông cạnh nhau, nhưng Mintaka cách khoảng 212 pc, Alnitak khoảng 226 pc và Alnilam khoảng 606 pc [@vanleeuwen2007], @fig:dst-mis-constellations. Năm ngôi sao của chòm Bắc Đẩu đúng là nằm giữa 24 và 27 pc, nhưng Dubhe và Alkaid, ở hai đầu của nó, ở xa hơn. Thị sai ở @sec:dst-parallax cho từng khoảng cách này. Nhìn từ một ngôi sao khác, các hình mẫu sẽ thay đổi.
:::

::: figure fig:dst-mis-constellations {fig=a1-06-mis-constellations width=1}
Hai chòm sao nhìn từ bên cạnh: khoảng cách của mỗi ngôi sao tính từ thị sai Hipparcos [@vanleeuwen2007] theo vị trí của nó trên bầu trời, phía đông ở bên trái. Các thanh trải các khoảng cách ứng với thị sai cộng và trừ sai số chuẩn của nó. (a) Chín ngôi sao sáng của chòm Lạp Hộ nằm giữa 77 và 714 pc. (b) Năm ngôi sao của chòm Bắc Đẩu nằm giữa 24 và 27 pc, với Alkaid ở 32 pc và Dubhe ở 38 pc. Kích thước của một chấm tăng theo độ sáng của ngôi sao.
:::
