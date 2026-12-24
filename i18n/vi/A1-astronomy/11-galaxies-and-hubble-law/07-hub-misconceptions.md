---
title: Những sai lầm thường gặp về thiên hà và định luật Hubble
source: content/A1-astronomy/11-galaxies-and-hubble-law/07-hub-misconceptions.md
source_hash: "ca0021aa"
translator: agent:m1ch12
reviewed_by: ""
---

Định luật Hubble là công thức ngắn, và dễ gợi ra vài hình dung sai. Mỗi khung dưới đây nêu tên từng hình dung sai, nói vì sao hình dung đó sai và chỉ tới mục giải quyết vấn đề.

::: misconception mis:hub-flight (Các thiên hà bay xuyên qua không gian ra xa ta)
"Các thiên hà lao ra xa xuyên qua không gian, như các mảnh của quả bom." Các thiên hà có chuyển động xuyên qua không gian, nhưng chỉ với vài trăm kilômét trên giây, @law:hub-hubble-law. Bài thực hành cho mỗi thiên hà vận tốc riêng $\qty{300}{km/s}$, và độ tản khớp với giá trị đó, @sec:hub-sdss-lab. Các vận tốc lớn của định luật tăng theo khoảng cách và thuộc về điều khác hẳn. Khoảng cách giữa các nhóm thiên hà tăng, trong khi bản thân các thiên hà giữ nguyên kích thước, @sec:hub-hubble-law. Chương 12 giải thích sự tăng này là sự giãn nở của không gian.
:::

::: misconception mis:hub-centre (Định luật Hubble đặt Ngân Hà ở trung tâm)
"Mọi thiên hà đều ra xa ta, nên Ngân Hà hẳn nằm ở trung tâm." Từ bất kì hạt nho khô nào trong ổ bánh đang nở, mọi hạt nho khác đều ra xa, càng xa càng nhanh, @fig:hub-raisin. Phép tính đại số ở @sec:hub-hubble-law cho cùng định luật, với cùng $H_0$, cho người quan sát trên bất kì thiên hà nào. Ngân Hà cũng không đứng yên. Chính phép khớp của Hubble đã thấy Mặt Trời chuyển động so với các tinh vân, và chương trình `hubblefit` tìm được tốc độ $\qty{317}{km/s}$ từ bảng của ông. Ngân Hà là thiên hà xoắn ốc lớn giữa nhiều thiên hà khác, @sec:hub-galaxies.
:::

::: misconception mis:hub-andromeda (Andromeda ra xa như các thiên hà khác)
"Mọi thiên hà đều ra xa ta, nên Andromeda cũng vậy." Tinh vân xoắn ốc đầu tiên được đo vận tốc lại tiến về phía ta, @sec:hub-hubble-law. Các tấm kính ảnh năm 1912 của Slipher cho M31 tiến lại với vận tốc 284 đến $\qty{308}{km/s}$ [@slipher1913], và giá trị ngày nay là $\qty{300}{km/s}$ [@mcconnachie2012]. Vận tốc ấy có phần đến từ chuyển động của Mặt Trời quanh Ngân Hà. Khi bỏ phần đó đi, M31 tiến về Ngân Hà với $\qty{109.3}{km/s} \pm \qty{4.4}{km/s}$, gần như trực diện [@vandermarel2012]. Định luật Hubble đúng ở bên ngoài Nhóm Địa phương. Ở khoảng cách của M31, định luật chỉ cho chừng $\qty{55}{km/s}$, và lực hút giữa hai thiên hà thắng thế.
:::

::: misconception mis:hub-inside (Các thiên hà là những cụm sao bên trong Ngân Hà)
"Những đốm mờ nhòe trên bầu trời là các đám mây sao bên trong Ngân Hà." Đó là lập trường của Shapley năm 1920, @sec:hub-nebulae. Các sao Cepheid của Hubble chấm dứt quan điểm ấy. M31 cách ta $\qty{783}{kpc}$ [@mcconnachie2012], gấp 13 lần bề rộng của cả Ngân Hà lớn theo Shapley, @fig:hub-debate. Các cụm sao thật của Ngân Hà gần hơn nhiều: cụm sao cầu M3 nằm ở $\qty{10.2}{kpc}$, @sec:mwy-globular-clusters. Các thiên hà trong bài thực hành xa hơn M31 từ 57 đến 307 lần. Mỗi thiên hà chứa hàng tỉ sao, và các thiên hà lớn hơn có những cụm sao riêng.
:::

::: misconception mis:hub-doppler (Dịch chuyển đỏ là dịch chuyển Doppler ở mọi khoảng cách)
"Dịch chuyển đỏ luôn đo tốc độ xuyên qua không gian, $v = c z$." Với các thiên hà của chương này, có $z$ dưới chừng 0,1, công thức $v = c z$ của @eq:spc-radial-velocity dùng tốt. Xa hơn, công thức thất bại, @sec:hub-hubble-law. Ở $z = 0{,}1$, hiệu chỉnh bậc nhất đã là 8 phần trăm, và hiệu chỉnh này nâng kết quả khớp của @fig:hub-modern-law từ 73,39 lên 75,77. Thiên hà 4590 của @fig:hub-opening có $z = 8{,}50$ [@carnall2023], nên $c z$ sẽ gấp 8,5 lần tốc độ ánh sáng. Chương 12 hiểu $1 + z$ là thừa số mà không gian đã giãn ra trong lúc ánh sáng đi.
:::

::: misconception mis:hub-first (Hubble là người đầu tiên thấy sự giãn nở)
"Hubble đã phát hiện ra rằng vũ trụ giãn nở." Những người khác đã đi trước ông. Đến năm 1917, Slipher đã thấy 21 trong 25 tinh vân xoắn ốc của ông ra xa [@slipher1917, p. 405]. Năm 1927, Lemaître suy ra vũ trụ giãn nở từ lí thuyết của Einstein, @sec:hub-hubble-law. Ông thấy vận tốc tỉ lệ với khoảng cách, với $\qty{625}{km/(s Mpc)}$ từ 42 tinh vân [@lemaitre1927; @lemaitre2013, p. 1643]. Năm 1929, Hubble thêm khoảng cách, với các vận tốc phần lớn do Slipher đo, và định luật trở nên vững chắc [@hubble1929; @luminet2013]. Năm 1931, Lemaître tự dịch bài báo của mình sang tiếng Anh và bỏ đoạn chứa giá trị hằng số của ông [@luminet2013]. Hubble không khẳng định vũ trụ giãn nở vào năm 1929, và ông còn hoài nghi điều đó trong nhiều năm [@luminet2013].
:::
