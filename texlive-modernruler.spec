%global tl_name modernruler
%global tl_revision 79059

Name:		texlive-%{tl_name}
Epoch:		1
Version:	2.2.0
Release:	%{tl_revision}.1
Summary:	Flexible ruler and annotation commands with key-value support and vertical wr...
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/modernruler
License:	mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/modernruler.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/modernruler.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides a versatile set of commands for drawing rules and
creating annotations in LaTeX. While standard LaTeX rules can be rigid,
this package introduces more flexible alternatives: \mruleth (horizontal
rules), \mruletv (vertical rules), and \undernote (underlined
annotations). Key Features: Key-Value Interface: All commands support a
consistent key-value syntax for adjust dimensions (width, height,
depth), colors, and dash patterns (dash, dash-len, gap-len). Underline
Annotations: The \undernote command allows users to attach descriptive
notes to underlined text. It automatically handles positioning, spacing
between multiple notes, and provides options for various border styles
(solid or dashed boxes). Vertical Writing Compatibility: Designed with
multilingual typesetting in mind, the package is compatible with
vertical writing modes, ensuring that rules and notes are oriented
correctly. Customization: Users can update package-wide dfaults at any
point in the document using a dedicated set of \SetUNote... commands.

