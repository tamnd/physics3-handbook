---
title: Những quan niệm sai về quang phổ
source: content/A1-astronomy/05-spectra/07-spc-misconceptions.md
source_hash: "0dc7029b"
translator: agent:m1ch12
reviewed_by: ""
---

Ánh sáng của một ngôi sao gần như là tất cả những gì các nhà thiên văn nhận được từ nó, và những ý tưởng sai về ánh sáng đó rất phổ biến. Mỗi khung dưới đây nêu một ý tưởng, nói vì sao nó sai và chỉ đến mục giải quyết nó.

::: misconception mis:spc-red-hot (Sao đỏ thì nóng và sao lam thì nguội)
"Đỏ là nóng và lam là lạnh, như trên vòi nước." Với một vật phát sáng thì ngược lại. Betelgeuse, màu đỏ, có chỉ số màu $B - V = 1{,}85$, và Rigel, màu trắng ngả lam, có $B - V = -0{,}03$ [@hoffleit1991]. Theo định luật Wien, @eq:spc-wien, đỉnh phổ của một vật đen dời về phía bước sóng ngắn hơn khi nó nóng lên. Vậy sao đỏ là sao nguội hơn và sao lam là sao nóng hơn, @sec:spc-blackbody. Dấu đỏ và dấu lam trên vòi nước là một quy ước cho con người, không phải một định luật của ánh sáng.
:::

::: misconception mis:spc-line-gap (Các vạch tối là những khe không có ánh sáng)
"Một vạch tối là một chỗ trong quang phổ mà ngôi sao không phát ra chút ánh sáng nào." Các vạch chỉ tối khi đặt cạnh ánh sáng chói xung quanh chúng. Ở tâm vạch D2 của natri, thông lượng của Mặt Trời bằng 4,5 phần trăm nền liên tục, và ở tâm vạch D1 bằng 5,3 phần trăm [@kurucz2005], @fig:spc-mis-line-depth. Lớp khí bên trên bề mặt Mặt Trời lấy ánh sáng đi ở các bước sóng này. Nó phát lại một phần, nhưng nó nguội hơn các lớp bên dưới, nên nó phát ra ít hơn, @sec:spc-sun-lines.
:::

::: figure fig:spc-mis-line-depth {fig=a1-05-mis-line-depth width=0.8}
Các vạch D của natri trong atlas Kitt Peak của Mặt Trời nhìn như một ngôi sao, ở bước đầy đủ $\qty{0.0005}{nm}$ của nó [@kurucz2005]: thông lượng chia cho nền liên tục theo bước sóng trong không khí. Các chấm đánh dấu đáy của hai vạch, 0,045 với D2 ở $\qty{588.995}{nm}$ và 0,053 với D1 ở $\qty{589.592}{nm}$. Không vạch nào xuống đến không.
:::

::: misconception mis:spc-colour-makeup (Màu của một ngôi sao cho biết thành phần của nó)
"Một sao lam được làm từ những nguyên tố khác với một sao đỏ." Màu của một vật nóng đến từ nhiệt độ của nó, @sec:spc-blackbody. Một que cời bằng sắt trong lửa phát sáng đỏ, rồi cam, rồi trắng ngả vàng khi nóng lên, và nó vẫn là sắt. Thành phần hiện ra trong các vạch, không phải trong màu của ánh sáng phát ra. Mỗi nguyên tố có các bước sóng riêng, và các vạch của hiđrô, natri và sắt được nhận ra nhờ chỗ của chúng trong quang phổ, @sec:spc-lines.
:::

::: misconception mis:spc-doppler-colour (Một ngôi sao đi ra xa trông đỏ hơn)
"Một ngôi sao đi ra xa ta trông đỏ hơn, và một ngôi sao lại gần trông lam hơn." Dịch chuyển Doppler nhân mọi bước sóng với cùng một thừa số $1 + z$, và ánh sáng phát ra của một ngôi sao là một đường cong rộng. Ở $\qty{100}{km/s}$, gần bằng vận tốc xuyên tâm của sao Barnard, $z = 3{,}3 \times 10^{-4}$. Khi đó đỉnh phổ của một vật đen 5772 K dời từ $\qty{502.0}{nm}$ đến $\qty{502.2}{nm}$, @fig:spc-mis-doppler-colour. Mắt không thể thấy điều đó. Độ dịch hiện ra trong các vạch hẹp, đo bằng một máy quang phổ, @sec:spc-doppler.
:::

::: figure fig:spc-mis-doppler-colour {fig=a1-05-mis-doppler-colour width=1}
Ánh sáng phát ra của một vật đen ở 5772 K theo định luật Planck, mỗi đường cong chia cho đỉnh của chính nó, theo bước sóng. Đường cong của một nguồn đi ra xa với tốc độ $\qty{100}{km/s}$ nằm trùng lên đường cong khi đứng yên: đỉnh của nó chỉ dời $\qty{0.2}{nm}$. Chỉ một dịch chuyển đỏ 0,1, như với một thiên hà ở xa, mới dời đỉnh đi $\qty{50}{nm}$, từ $\qty{502}{nm}$ đến $\qty{552}{nm}$. Dải tô màu là ánh sáng khả kiến.
:::

::: misconception mis:spc-hot-gas (Một chất khí nóng luôn cho một quang phổ liên tục)
"Mọi thứ nóng đều phát sáng với đủ mọi màu." Một chất rắn, một chất lỏng hay một chất khí đặc khi nóng thì đúng như vậy. Một chất khí loãng khi nóng thì không: nó cho các vạch sáng trên một nền tối, ở các bước sóng của các nguyên tử của nó. Một đèn đường natri kiểu cũ cho các vạch D màu vàng và gần như không gì khác, @fig:spc-predict, và một biển hiệu neon cho các vạch đỏ của neon. Đây là một trong ba định luật Kirchhoff, @sec:spc-lines.
:::

::: misconception mis:spc-black-body (Vật đen thì có màu đen)
"Một vật đen là một vật có màu đen." Cái tên có nghĩa là một vật hấp thụ mọi ánh sáng chiếu tới nó và không phản xạ chút nào. Nó vẫn phát sáng theo nhiệt độ của chính nó. Ở nhiệt độ phòng, $\qty{300}{K}$, ánh sáng nó phát ra có đỉnh gần $\qty{9.7}{\mu m}$ trong vùng hồng ngoại theo @eq:spc-wien, nên nó trông đen. Mặt Trời phát sáng gần như một vật đen ở 5772 K và là vật sáng nhất trên bầu trời, @sec:spc-blackbody.
:::
