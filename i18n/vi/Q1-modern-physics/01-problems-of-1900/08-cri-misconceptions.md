---
title: Những quan niệm sai
source: content/Q1-modern-physics/01-problems-of-1900/08-cri-misconceptions.md
source_hash: "1d0c3374"
translator: agent
reviewed_by: ""
---

Sáu ý tưởng sai về vật lí năm 1900 rất phổ biến, trong sách cũng như trên lớp. Mỗi ý tưởng dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:cri-small-gaps (Năm 1900 vật lí chỉ còn vài lỗ hổng nhỏ)
Bài giảng năm 1900 của Kelvin nêu hai đám mây, không phải một nền vật lí đã hoàn tất (@sec:cri-classical-physics). Chưa ai tìm thấy trong các bài viết của ông câu nói rằng vật lí chỉ còn phải đo thêm chữ số thập phân tiếp theo. Các lỗ hổng không nhỏ. Chương này tìm thấy bốn thất bại của cùng một bộ giả thiết. Hiđrô ở $\qty{50}{K}$ có $C_V = \frac{3}{2}R$ thay vì $\frac{7}{2}R$ theo sự phân bố đều năng lượng (@ex:cri-hydrogen-cold), và năng lượng trong hốc là vô hạn (@sec:cri-cavity). Nguyên tử cổ điển sụp đổ trong $\qty{1.56e-11}{s}$ (@ex:cri-collapse). Dưới ánh sáng $\qty{1}{W/m^2}$, các electron của Lenard rời kim loại ngay lập tức chứ không phải sau $\qty{32}{s}$ (@est:cri-delay). Mỗi thất bại đòi hỏi một nền vật lí mới, không phải một chữ số thập phân tốt hơn.
:::

::: misconception mis:cri-uv-planck (Thảm hoạ tử ngoại đưa Planck đến lượng tử)
Planck tìm ra định luật của ông vào tháng 10 năm 1900 để khớp với các phép đo của Rubens và Kurlbaum ở vùng hồng ngoại xa, nơi định luật Rayleigh-Jeans gần đúng. Định luật cũng phải khớp với các phép đo của Lummer và Pringsheim ở bước sóng ngắn hơn [@kragh2000]. Ông không dùng sự phân bố đều năng lượng. Ghi chú tháng 6 năm 1900 của Rayleigh có một thừa số làm năng lượng giảm ở bước sóng ngắn [@rayleigh1900]. Định luật với hằng số của @sec:cri-cavity có từ năm 1905 [@jeans1905]. Tên gọi "thảm hoạ tử ngoại" có từ năm 1911, trong một bài báo của Paul Ehrenfest [@ehrenfest1911]. Thảm hoạ này cho thấy vì sao vật lí cổ điển phải thất bại, nhưng nó đến sau lượng tử, không phải trước. Chương 3 kể lại thứ tự các sự kiện.
:::

::: misconception mis:cri-vibration-half (Một dao động nhận $\frac{1}{2}k_\mathrm{B}T$)
@thm:cri-equipartition cho $\frac{1}{2}k_\mathrm{B}T$ cho mỗi số hạng bậc hai của năng lượng, không phải cho mỗi chuyển động. Dao động có hai số hạng như vậy, động năng và thế năng của lò xo (@der:cri-half-kt), nên nó nhận $k_\mathrm{B}T$. Số liệu của @sec:cri-equipartition phù hợp với điều đó. Mỗi nguyên tử trong vật rắn dao động theo ba hướng, nên một mol có $3R$, đó là định luật Dulong-Petit. Nếu mỗi dao động chỉ nhận $\frac{1}{2}k_\mathrm{B}T$, một mol sẽ chỉ có $\frac{3}{2}R = \qty{12.5}{J/(mol.K)}$. Đồng có $\qty{24.4}{J/(mol.K)}$ ở $\qty{298}{K}$ và chì có $\qty{26.8}{J/(mol.K)}$ (@fig:cri-solids). Hiđrô ở $\qty{3000}{K}$, khi dao động đã được giải phóng, có $C_V = 3{,}46R$ [@chase1998]. Giá trị này gần $\frac{7}{2}R$ của ba chuyển động tịnh tiến, hai chuyển động quay và một dao động có hai số hạng. Nó cao hơn hẳn $3R$ mà $\frac{1}{2}k_\mathrm{B}T$ cho mỗi dao động sẽ cho.
:::

::: misconception mis:cri-rj-everywhere (Định luật Rayleigh-Jeans sai ở mọi tần số)
Định luật của @sec:cri-cavity sai ở tần số cao nhưng đúng ở tần số thấp. Ở đó mỗi mode có $h\nu \ll k_\mathrm{B}T$, theo ngôn ngữ của Chương 3. Bạn thấy điều này trong @fig:cri-misc-ratio, hình vẽ tỉ số giữa định luật và phổ của bức xạ phông vi sóng vũ trụ. Ở điểm thấp nhất của FIRAS, $\qty{68}{GHz}$, định luật lớn gấp 1,93 lần (@ex:cri-firas-low), và tỉ số giảm về 1 ở dưới đó. So với định luật của Chương 3, vốn khớp với mọi điểm của FIRAS, tỉ số là 1,037 ở $\qty{4.08}{GHz}$. Đó là tần số mà ở đó bức xạ phông được tìm ra năm 1965. Ở $\qty{1.42}{GHz}$, vạch của hiđrô mà các kính thiên văn vô tuyến dùng, tỉ số là 1,013. Các nhà thiên văn vô tuyến ghi độ sáng của bầu trời dưới dạng nhiệt độ theo định luật Rayleigh-Jeans, vì ở đó nó chính xác đến khoảng một phần trăm.
:::

::: figure fig:cri-misc-ratio {fig=q1-01-misc-ratio width=0.8}
Định luật Rayleigh-Jeans ở $\qty{2.725}{K}$ chia cho độ chói đo được của bức xạ phông vi sóng vũ trụ (chấm, FIRAS [@fixsen1996]) và cho định luật của Chương 3 (đường cong), theo tần số. Tỉ số là 1,93 ở điểm thấp nhất của FIRAS và tiến về 1 ở tần số thấp. Các vạch đánh dấu vạch của hiđrô ở $\qty{1.42}{GHz}$ và tần số mà ở đó bức xạ phông được tìm ra năm 1965, $\qty{4.08}{GHz}$.
:::

::: misconception mis:cri-brighter-faster (Ánh sáng mạnh hơn giải phóng các electron nhanh hơn)
Năm 1902 Lenard thấy rằng năng lượng lớn nhất của các electron không phụ thuộc vào công suất của ánh sáng [@lenard1902]. Ánh sáng mạnh hơn cùng màu giải phóng nhiều electron hơn, và dòng điện lớn hơn, nhưng hiệu điện thế hãm, hiệu điện thế chặn được tất cả chúng, vẫn như cũ (@fig:cri-iv-sketch). Điều làm thay đổi năng lượng lớn nhất là màu của ánh sáng: ánh sáng có bước sóng ngắn hơn cần một hiệu điện thế hãm lớn hơn. Một sóng dự đoán ngược lại ở cả hai điểm (@sec:cri-light-electrons). Chương 4 cho năng lượng theo tần số từ các phép đo của Millikan.
:::

::: misconception mis:cri-one-colour (Một vật nóng phát sáng với một màu)
Vật rắn nóng phát ra một dải liên tục các bước sóng, không phải một màu. Màu mà bạn thấy là hỗn hợp. Trong @fig:cri-misc-colour bạn thấy hình dạng đo được của phổ, mà Chương 3 suy ra, ở bốn nhiệt độ. Ở $\qty{1000}{K}$ vật phát ra ánh sáng trên mỗi nanômét ở $\qty{650}{nm}$ nhiều gấp 3000 lần ở $\qty{450}{nm}$, nên nó trông đỏ thẫm. Ở $\qty{3000}{K}$ thừa số chỉ còn 4,2, và hỗn hợp trông trắng vàng. Bóng đèn sợi đốt của thí nghiệm cho một dải từ $\qty{423}{nm}$ đến xa hơn $\qty{600}{nm}$ (@fig:cri-lab-spectra). Chất khí gồm các nguyên tử thì khác: nó cho các vạch (@sec:cri-atoms). Đèn natri trông vàng vì nó cho hai vạch gần $\qty{589}{nm}$, không phải vì nó là vật nóng ở một nhiệt độ nào đó.
:::

::: figure fig:cri-misc-colour {fig=q1-01-misc-colour width=0.8}
Hình dạng của phổ của một vật nóng trong vùng nhìn thấy, theo định luật của Chương 3, ở bốn nhiệt độ, mỗi đường chia cho giá trị của nó ở $\qty{700}{nm}$. Mỗi đường cong phủ mọi màu; nhiệt độ làm thay đổi độ dốc. Một vật ở $\qty{5800}{K}$, gần nhiệt độ bề mặt của Mặt Trời, phát ra ánh sáng lam nhiều hơn ánh sáng đỏ một chút, và hỗn hợp của nó trông trắng.
:::
